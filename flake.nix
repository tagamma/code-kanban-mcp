{
  description = "Code Kanban MCP - FastMCP server for VS Code Kanban boards";

  inputs = {
    nixpkgs.url = "github:nixos/nixpkgs/nixos-unstable";

    pyproject-nix = {
      url = "github:pyproject-nix/pyproject.nix";
      inputs.nixpkgs.follows = "nixpkgs";
    };

    uv2nix = {
      url = "github:pyproject-nix/uv2nix";
      inputs.pyproject-nix.follows = "pyproject-nix";
      inputs.nixpkgs.follows = "nixpkgs";
    };

    pyproject-build-systems = {
      url = "github:pyproject-nix/build-system-pkgs";
      inputs.pyproject-nix.follows = "pyproject-nix";
      inputs.uv2nix.follows = "uv2nix";
      inputs.nixpkgs.follows = "nixpkgs";
    };
  };

  outputs = {
    self,
    nixpkgs,
    uv2nix,
    pyproject-nix,
    pyproject-build-systems,
    ...
  }: let
    # Support common systems
    forAllSystems = nixpkgs.lib.genAttrs ["x86_64-linux" "aarch64-linux" "aarch64-darwin"];
  in {
    devShells = forAllSystems (system: let
      pkgs = nixpkgs.legacyPackages.${system};
      python = pkgs.python312;

      # Load uv workspace
      workspace = uv2nix.lib.workspace.loadWorkspace {workspaceRoot = ./.;};

      # Create package overlay from workspace
      overlay = workspace.mkPyprojectOverlay {
        sourcePreference = "wheel"; # Faster builds
      };

      # Build fixups overlay for any package-specific overrides
      pyprojectOverrides = _final: _prev: {
        # AI-NOTE: Add package-specific build fixes here if needed
        # For example, if fastmcp needs special handling
      };

      # Construct Python package set
      pythonSet =
        (pkgs.callPackage pyproject-nix.build.packages {
          inherit python;
        }).overrideScope (
          nixpkgs.lib.composeManyExtensions [
            pyproject-build-systems.overlays.default
            overlay
            pyprojectOverrides
          ]
        );

      # Create editable overlay for development
      editableOverlay = workspace.mkEditablePyprojectOverlay {
        root = "$REPO_ROOT";
      };

      # Override for editable development
      editablePythonSet = pythonSet.overrideScope (
        nixpkgs.lib.composeManyExtensions [
          editableOverlay
          (final: prev: {
            # AI-NOTE: Development-specific overrides can go here
          })
        ]
      );

      # Build development virtual environment
      virtualenv = editablePythonSet.mkVirtualEnv "code-kanban-mcp-dev-env" workspace.deps.default;
    in {
      # Main development shell with editable code-kanban-mcp package
      default = pkgs.mkShell {
        packages = [
          virtualenv
          pkgs.uv
        ];

        env =
          {
            # Don't create venv using uv (we use Nix-managed one)
            UV_NO_SYNC = "1";
            # Force uv to use nixpkgs Python
            UV_PYTHON = python.interpreter;
            # Prevent uv from downloading Python
            UV_PYTHON_DOWNLOADS = "never";
          }
          // nixpkgs.lib.optionalAttrs pkgs.stdenv.isLinux {
            # Required for binary wheels on Linux
            LD_LIBRARY_PATH = nixpkgs.lib.makeLibraryPath pkgs.pythonManylinuxPackages.manylinux1;
          };

        shellHook = ''
          # Clear Python path to avoid conflicts
          unset PYTHONPATH

          # Set repository root for editable installs
          export REPO_ROOT=$(pwd)

          echo "🎯 Code Kanban MCP development environment loaded"
          echo "Python: $(python --version)"
          echo "Dependencies: fastmcp, httpx, pydantic"
          echo ""
          echo "Available commands:"
          echo "  code-kanban-mcp --help    # Show MCP server help"
          echo "  uv lock                   # Update dependencies"
          echo "  pytest                    # Run tests (when available)"
        '';
      };

      # Simpler impure shell that just provides Python + uv
      impure = pkgs.mkShell {
        packages = [
          python
          pkgs.uv
        ];

        env =
          {
            UV_PYTHON_DOWNLOADS = "never";
            UV_PYTHON = python.interpreter;
          }
          // nixpkgs.lib.optionalAttrs pkgs.stdenv.isLinux {
            LD_LIBRARY_PATH = nixpkgs.lib.makeLibraryPath pkgs.pythonManylinuxPackages.manylinux1;
          };

        shellHook = ''
          unset PYTHONPATH
          echo "🎯 Code Kanban MCP impure development environment"
          echo "Use 'uv sync' to install dependencies"
        '';
      };
    });

    # Package the MCP server for clean STDIO usage
    packages = forAllSystems (system: let
      pkgs = nixpkgs.legacyPackages.${system};
      python = pkgs.python312;

      # Load workspace and create package set (same as devShell)
      workspace = uv2nix.lib.workspace.loadWorkspace {workspaceRoot = ./.;};
      overlay = workspace.mkPyprojectOverlay {
        sourcePreference = "wheel";
      };
      pyprojectOverrides = _final: _prev: {};

      pythonSet =
        (pkgs.callPackage pyproject-nix.build.packages {
          inherit python;
        }).overrideScope (
          nixpkgs.lib.composeManyExtensions [
            pyproject-build-systems.overlays.default
            overlay
            pyprojectOverrides
          ]
        );

      # Build the actual package (not editable)
      code-kanban-mcp-pkg = pythonSet.code-kanban-mcp;
    in {
      default = code-kanban-mcp-pkg;
    });

    # App output for running the MCP server
    apps = forAllSystems (system: {
      default = {
        type = "app";
        program = "${self.packages.${system}.default}/bin/code-kanban-mcp";
      };
    });
  };
}
