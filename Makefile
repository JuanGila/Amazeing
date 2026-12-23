## TERMINAL-RENDERING VARS
ESC				:= $(shell printf '\033')
RESET			:= $(ESC)[0m
BOLD			:= $(ESC)[1m
DIM				:= $(ESC)[2m
BLACK			:= $(ESC)[30m
RED				:= $(ESC)[1;31m
GREEN			:= $(ESC)[1;32m
YELLOW			:= $(ESC)[1;33m
BLUE			:= $(ESC)[1;34m
MAGENTA			:= $(ESC)[1;35m
CYAN			:= $(ESC)[1;36m
WHITE			:= $(ESC)[37m
STEP		    = @printf '$(BLUE)==>$(RESET) %s\n' "$(1)"
INFO 			= @printf '$(CYAN)[INFO]$(RESET) %s\n' "$(1)"
DOWNLOAD 		= @printf '$(BLUE)[DOWNLOAD]$(RESET) %s\n' "$(1)"
SUCCESS 		= @printf '$(GREEN)[SUCCESS]$(RESET) %s\n' "$(1)"
WARNING 		= @printf '$(YELLOW)[WARNING]$(RESET) %s\n' "$(1)"
ERROR 			= @printf '$(RED)[ERROR]$(RESET) %s\n' "$(1)"
CONFIG 			= @printf '$(MAGENTA)[CONFIG]$(RESET) %s\n' "$(1)"
CLEAN 			= @printf '$(YELLOW)[CLEAN]$(RESET) %s\n' "$(1)"
BUILD 			= @printf '$(CYAN)[BUILD]$(RESET) %s\n' "$(1)"
MUTED 			= @printf '$(DIM)$(WHITE)%s$(RESET)\n' "$(1)"
SECTION			= @printf '\n$(BOLD)$(MAGENTA)=== %s ===$(RESET)\n' "$(1)"
OK				= @printf '$(GREEN)✔ %s$(RESET)\n' "$(1)"
# Progress
PROGRESS = @printf '$(CYAN)[%s/%s]$(RESET) %s\n' "$(1)" "$(2)" "$(3)"
# Failed operation
FAIL = @printf '$(RED)✘ %s$(RESET)\n' "$(1)"

## DIRECTORIES
MAIN_DIR			:= ./
MAZE_MAIN_DIR 		:= a_maze_ing.py
TEST_DIR			:= $(MAIN_DIR)tests
TEST_FILES			?=
TEST_FLAGS			?= -q
CONFIG_DIR			:= $(MAIN_DIR)config
CONFIG_FILE			?= $(CONFIG_DIR)/config.txt
DEPENDENCIES_DIR	:= $(MAIN_DIR)dependencies
DEPENDENCIES_PIP	:= $(DEPENDENCIES_DIR)/requirements.txt
VENV_DIR 			:= $(MAIN_DIR).venv
ifeq ($(OS),Windows_NT)
CMD_PYTHON 			:= python -m
VENV_PYTHON_DIR 	:= $(VENV_DIR)/Scripts/python.exe
else
CMD_PYTHON 			:= python3 -m
VENV_PYTHON_DIR 	:= $(VENV_DIR)/bin/python
endif
VENV_PIP_DIR		:= $(VENV_PYTHON_DIR) -m pip
VENV_STAMP_DIR 		:= $(VENV_DIR)/.requirements-installed

## COMMANDS
CMD_MYPY			:= $(VENV_PYTHON_DIR) -m mypy
MYPY_FLAGS			:= --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs
CMD_FLAKE8			:= $(VENV_PYTHON_DIR) -m flake8
FLAKE8_FLAGS		:= --ignore=
CMD_RM				:= rm -rf
CMD_EXEC			:= -exec
CMD_FIND			:= find . -type d -name
LINT_TARGET			?= .

ifeq ($(V),1)
Q :=
else
Q := @
endif

define CLEAN_TARGET
	$(Q)if [ -n "$$($(CMD_FIND) '$(1)' -print -quit 2>/dev/null)" ]; then \
		echo "Removing -> $(1) ..."; \
		$(CMD_FIND) "$(1)" $(CMD_EXEC) $(CMD_RM) {} +; \
	fi
endef

.PHONY: all re install run debug build clean fclean lint lint-strict test help

# all: lint test

$(VENV_DIR):
	$(call SECTION, Virtual Enviroment)
	$(call INFO, Creating virtual environment ...)
	$(Q)$(CMD_PYTHON) venv $(VENV_DIR)
	$(call SUCCESS, Virtual environment created.)

$(VENV_STAMP_DIR): $(VENV_DIR) $(DEPENDENCIES_PIP)
	$(call SECTION, Project Dependencies)
	$(call DOWNLOAD, Updating pip ...)
	$(Q)$(VENV_PIP_DIR) install --upgrade pip
	$(call DOWNLOAD, Installing project dependencies ...)
	$(Q)$(VENV_PIP_DIR) install -r $(DEPENDENCIES_PIP)
	$(Q)touch $@
	$(call SUCCESS, Dependencies installed successfully.)

install: $(VENV_STAMP_DIR)
	$(call SECTION, Installing)
	$(call INFO, Installing project in editable mode ...)
	$(call MUTED, $(VENV_PIP_DIR) install -e)
	# $(Q)$(VENV_PIP_DIR) install -e $(DEPENDENCIES_DIR)
	$(call SUCCESS, Environment ready.)

run: install
	$(call SECTION, Runing App)
	$(call INFO, Starting maze application ...)
	$(call CONFIG, Configuration: $(CONFIG_FILE)$(RESET))
	$(Q)$(VENV_PYTHON_DIR) $(MAZE_MAIN_DIR) $(CONFIG_FILE)
# ANTERIORMENTE -> $(Q)$(VENV_PYTHON_DIR) -m pdb $(MAZE_MAIN_DIR) $(CONFIG_FILE)
debug: install
	$(call SECTION, Debugging App)
	$(call INFO, Starting debugger ...)
	$(call CONFIG, Configuration: $(CONFIG_FILE)$(RESET))
	$(Q)$(VENV_PYTHON_DIR) pdb $(MAZE_MAIN_DIR) $(CONFIG_FILE)

build: install
	$(call SECTION, Building App)
	$(call BUILD, Building project distribution ...)
	$(Q)$(VENV_PYTHON_DIR) -m build --outdir .
	$(call SUCCESS, Build completed successfully.)

clean:
	$(Q)echo ""
	$(call SECTION, Cleaning)
	$(call CLEAN, Cleaning project ...)
	$(call MUTED, Removing build artifacts/caches/temporary files ...)
	$(call CLEAN_TARGET,*.egg-info)
	$(call CLEAN_TARGET,__pycache__)
	$(call CLEAN_TARGET,.mypy_cache)
	$(call CLEAN_TARGET,.pytest_cache)
	$(Q)if [ -d "dist" ]; then \
		echo "Removing -> $(CMD_RM) dist/ ..."; \
		$(CMD_RM) dist/; \
	fi
	$(Q)if [ -d "build" ]; then \
		echo "Removing -> $(CMD_RM) build/ ..."; \
		$(CMD_RM) build/; \
	fi
	$(Q)if [ -n "$$($(CMD_FIND) 'mazegen-*.whl' -print -quit 2>/dev/null)" ]; then \
		echo "Removing -> mazegen-*.whl ..."; \
		find . -type f -name "mazegen-*.whl" $(CMD_EXEC) rm -f {} +; \
	fi
	$(Q)if [ -n "$$($(CMD_FIND) 'mazegen-*.tar.gz' -print -quit 2>/dev/null)" ]; then \
		echo "Removing -> mazegen-*.tar.gz ..."; \
		find . -type f -name "mazegen-*.tar.gz" $(CMD_EXEC) rm -f {} +; \
	fi
	$(call SUCCESS, Cleaning completed.)
	$(Q)echo ""

fclean: clean
	$(call SECTION, Full Cleaning)
	$(call CLEAN, Full project cleaning ...)
	$(Q)if [ -d $(VENV_DIR) ]; then \
		echo "Removing -> $(VENV_DIR) ..."; \
		$(CMD_RM) $(VENV_DIR); \
	fi
	$(call SUCCESS, Full cleaning completed.)
	$(Q)echo ""

lint: install
	$(call INFO, Running Flake8 on $(LINT_TARGET) ...)
	$(Q)$(CMD_FLAKE8) $(LINT_TARGET)
	$(call SUCCESS, Flake8 completed.)
	$(call INFO, Running MyPy on $(LINT_TARGET) ...)
	$(Q)$(CMD_MYPY) $(MYPY_FLAGS) $(LINT_TARGET)
	$(call SUCCESS, MyPy completed.)
	$(call OK, All lint checks passed.)

lint-strict: install
	$(call INFO, Running Flake8 on $(LINT_TARGET) ...)
	$(Q)$(CMD_FLAKE8) $(FLAKE8_FLAGS) $(LINT_TARGET)
	$(call SUCCESS, Flake8 completed.)
	$(call INFO, Running MyPy in strict mode on $(LINT_TARGET) ...)
	$(Q)$(CMD_MYPY) --strict $(LINT_TARGET)
	$(call SUCCESS, MyPy completed.)
	$(call OK, Strict lint checks passed.)

re:
	$(Q)$(MAKE) fclean
	$(Q)$(MAKE) build
	$(Q)$(MAKE) lint
	$(Q)$(MAKE) test


help:
	@printf '\n'
	@printf '$(BOLD)$(MAGENTA)  ╔══════════════════════════════════════════════╗$(RESET)\n'
	@printf '$(BOLD)$(MAGENTA)  ║              A-Maze-Ing                   ║$(RESET)\n'
	@printf '$(BOLD)$(MAGENTA)  ║           Project Makefile                ║$(RESET)\n'
	@printf '$(BOLD)$(MAGENTA)  ╚══════════════════════════════════════════════╝$(RESET)\n'
	@printf '\n'

	@printf '$(BOLD)$(CYAN)USAGE$(RESET)\n'
	@printf '  $(GREEN)make$(RESET) $(YELLOW)<target>$(RESET) [VARIABLE=value]\n'
	@printf '\n'

	@printf '$(BOLD)$(CYAN)AVAILABLE TARGETS$(RESET)\n'
	@printf '\n'
	@printf '  $(YELLOW)%-16s$(RESET) %s\n' 'all'          'Run all project checks (lint + test, if configured)'
	@printf '  $(YELLOW)%-16s$(RESET) %s\n' 'install'      'Create virtualenv and install project dependencies'
	@printf '  $(YELLOW)%-16s$(RESET) %s\n' 'run'          'Run the maze application'
	@printf '  $(YELLOW)%-16s$(RESET) %s\n' 'debug'        'Run the application with pdb debugger'
	@printf '  $(YELLOW)%-16s$(RESET) %s\n' 'build'        'Build project distributions'
	@printf '  $(YELLOW)%-16s$(RESET) %s\n' 'clean'        'Remove build artifacts, caches and generated files'
	@printf '  $(YELLOW)%-16s$(RESET) %s\n' 'fclean'       'Clean everything, including the virtual environment'
	@printf '  $(YELLOW)%-16s$(RESET) %s\n' 'lint'         'Run Flake8 and MyPy checks'
	@printf '  $(YELLOW)%-16s$(RESET) %s\n' 'lint-strict'  'Run Flake8 and MyPy in strict mode'
	@printf '  $(YELLOW)%-16s$(RESET) %s\n' 'test'         'Run project tests (if configured)'
	@printf '  $(YELLOW)%-16s$(RESET) %s\n' 're'           'Full clean, rebuild, lint and test'
	@printf '  $(YELLOW)%-16s$(RESET) %s\n' 'help'         'Display this help message'
	@printf '\n'

	@printf '$(BOLD)$(CYAN)CONFIGURATION VARIABLES$(RESET)\n'
	@printf '\n'
	@printf '  $(GREEN)%-20s$(RESET) %s\n' 'CONFIG_FILE' 'Maze configuration file'
	@printf '  $(GREEN)%-20s$(RESET) %s\n' 'TEST_FILES'   'Test files or paths to execute'
	@printf '  $(GREEN)%-20s$(RESET) %s\n' 'TEST_FLAGS'   'Pytest flags (default: -q)'
	@printf '  $(GREEN)%-20s$(RESET) %s\n' 'LINT_TARGET'  'Target for lint checks (default: .)'
	@printf '  $(GREEN)%-20s$(RESET) %s\n' 'V'            'Set to 1 to display executed commands'
	@printf '\n'

	@printf '$(BOLD)$(CYAN)EXAMPLES$(RESET)\n'
	@printf '\n'
	@printf '  $(DIM)$$$(RESET) make install\n'
	@printf '  $(DIM)$$$(RESET) make run\n'
	@printf '  $(DIM)$$$(RESET) make run CONFIG_FILE=config/custom.txt\n'
	@printf '  $(DIM)$$$(RESET) make debug\n'
	@printf '  $(DIM)$$$(RESET) make build\n'
	@printf '  $(DIM)$$$(RESET) make lint LINT_TARGET=src\n'
	@printf '  $(DIM)$$$(RESET) make lint-strict\n'
	@printf '  $(DIM)$$$(RESET) make test TEST_FILES=tests/test_maze.py\n'
	@printf '  $(DIM)$$$(RESET) make V=1 run\n'
	@printf '  $(DIM)$$$(RESET) make clean\n'
	@printf '  $(DIM)$$$(RESET) make fclean\n'
	@printf '  $(DIM)$$$(RESET) make re\n'
	@printf '\n'

	@printf '$(BOLD)$(CYAN)WORKFLOW$(RESET)\n'
	@printf '\n'
	@printf '  $(BLUE)install$(RESET) --> $(BLUE)build$(RESET) --> $(BLUE)lint$(RESET) --> $(BLUE)test$(RESET)\n'
	@printf '\n'

	@printf '$(DIM)Tip: Run "make help" anytime to display this menu.$(RESET)\n'
	@printf '\n'
