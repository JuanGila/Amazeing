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
SECTION 		= @printf '\n$(BOLD)$(MAGENTA)━━━ %s ━━━$(RESET)\n' "$(1)"
# Progress
PROGRESS = @printf '$(CYAN)[%s/%s]$(RESET) %s\n' "$(1)" "$(2)" "$(3)"
# Successful operation
OK = @printf '$(GREEN)✔ %s$(RESET)\n' "$(1)"
# Failed operation
FAIL = @printf '$(RED)✘ %s$(RESET)\n' "$(1)"

MAIN_DIR			:= ./
MAZE_MAIN_DIR 		:= a_maze_ing.py
MAZE_TEST_DIR		:= $(MAIN_DIR)tests
TEST_FILES			?=
MAZE_CONFIG_DIR		:= $(MAIN_DIR)config
MAZE_CONFIG_FILE	?= $(MAZE_CONFIG_DIR)/config.txt
DEPENDENCIES_DIR	:= $(MAIN_DIR)dependencies
DEPENDENCIES_PIP	:= $(DEPENDENCIES_DIR)/requirements.txt

VENV_DIR 			:= .venv
ifeq ($(OS),Windows_NT)
CMD_PYTHON 			:= python -m
VENV_PYTHON_DIR 	:= $(VENV_DIR)/Scripts/python.exe
else
CMD_PYTHON 			:= python3 -m
VENV_PYTHON_DIR 	:= $(VENV_DIR)/bin/python
endif
VENV_PIP_DIR 		:= $(VENV_PYTHON_DIR) -m pip
VENV_PIP_DIR		:= $(VENV_PYTHON_DIR) -m pip
VENV_STAMP_DIR 		:= $(VENV_DIR)/.requirements-installed
CMD_MYPY			:= $(VENV_PYTHON_DIR) -m mypy .
MYPY_FLAGS			:= --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs
CMD_FLAKE8			:= $(VENV_PYTHON_DIR) -m flake8 .
FLAKE8_FLAGS		:= --ignore=
CMD_RM				:= rm -rf
CMD_EXEC			:= -exec
CMD_FIND			:= find . -type d -name
PYTEST_FLAGS		?= -q

ifeq ($(V),1)
Q :=
else
Q := @
endif

.PHONY: all re install run debug build clean fclean lint lint-strict test

all: lint test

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
	# $(Q)$(VENV_PIP_DIR) install -e $(DEPENDENCIES_PIP)
	$(call SUCCESS, Environment ready.)

run: install# ejecuta -> .venv/bin/python a_maze_ing.py config.txt
	$(call SECTION, Runing App)
	$(call INFO, Starting maze application ...)
	$(call CONFIG, Configuration: $(MAZE_CONFIG_FILE)$(RESET))
	$(Q)$(VENV_PYTHON_DIR) $(MAZE_MAIN_DIR) $(MAZE_CONFIG_FILE)

debug: install# ejecuta -> .venv/bin/python -m pdb a_maze_ing.py config.txt
	$(call SECTION, Debugging App)
	$(call INFO, Starting debugger ...)
	$(call CONFIG, Configuration: $(MAZE_CONFIG_FILE)$(RESET))
	$(Q)$(VENV_PYTHON_DIR) -m pdb $(MAZE_MAIN_DIR) $(MAZE_CONFIG_FILE)

build: install
	$(call SECTION, Building App)
	$(call BUILD, Building project distribution ...)
	$(Q)$(VENV_PYTHON_DIR) -m build --outdir .
	$(call SUCCESS, Build completed successfully.)
# Dentro de un Makefile necesitas $$ para que $ llegue al shell porque $( ...) sin escapar lo intenta interpretar make, no Bash.
clean:
	$(Q)echo ""
	$(call SECTION, Cleaning)
	$(call CLEAN, Cleaning project ...)
	$(call MUTED, Removing build artifacts, caches and temporary files.)
	@if [ -d "dist" ]; then \
		echo "Removing -> $(CMD_RM) dist/ ..."; \
		$(Q)$(CMD_RM) dist/; \
	fi
	@if [ -d "build" ]; then \
		echo "Removing -> $(CMD_RM) build/ ..."; \
		$(Q)$(CMD_RM) build/; \
	fi
	@if [ -n "$$($(CMD_FIND) '*.egg-info' -print -quit 2>/dev/null)" ]; then \
		echo "Removing -> $(CMD_FIND) *.egg-info $(CMD_EXEC) $(CMD_RM) {} +"; \
		$(Q)$(CMD_FIND) "*.egg-info" $(Q)$(CMD_EXEC) $(Q)$(CMD_RM) {} +; \
	fi
	@if [ -n "$$($(CMD_FIND) '__pycache__' -print -quit 2>/dev/null)" ]; then \
		echo "Removing -> __pycache__ ..."; \
		$(Q)$(CMD_FIND) "__pycache__" $(Q)$(CMD_EXEC) $(Q)$(CMD_RM) {} +; \
	fi
	@if [ -n "$$($(CMD_FIND) '.mypy_cache' -print -quit 2>/dev/null)" ]; then \
		echo "Removing -> .mypy_cache ..."; \
		$(Q)$(CMD_FIND) ".mypy_cache" $(Q)$(CMD_EXEC) $(Q)$(CMD_RM) {} +; \
	fi
	@if [ -n "$$($(CMD_FIND) '.pytest_cache' -print -quit 2>/dev/null)" ]; then \
		echo "Removing -> .pytest_cache ..."; \
		$(Q)$(CMD_FIND) ".pytest_cache" $(Q)$(CMD_EXEC) $(Q)$(CMD_RM) {} +; \
	fi
	@if [ -n "$$($(CMD_FIND) 'mazegen-*.whl' -print -quit 2>/dev/null)" ]; then \
		echo "Removing -> mazegen-*.whl ..."; \
		$(Q)$(CMD_FIND) "mazegen-*.whl" $(Q)$(CMD_EXEC) $(Q)$(CMD_RM)
	fi
	@if [ -n "$$($(CMD_FIND) 'mazegen-*.tar.gz' -print -quit 2>/dev/null)" ]; then \
		echo "Removing -> mazegen-*.tar.gz ..."; \
		$(Q)$(CMD_FIND) "mazegen-*.tar.gz" $(Q)$(CMD_EXEC) $(Q)$(CMD_RM)
	fi
	$(call SUCCESS, Cleaning completed.)
	$(Q)echo ""

fclean: clean
	$(call SECTION, Full Cleaning)
	$(call CLEAN, Full project cleaning ...)
	@if [ -d $(VENV_DIR) ]; then \
		echo "Removing -> $(Q)$(VENV_DIR) ..."; \
		$(Q)$(CMD_RM) $(Q)$(VENV_DIR); \
	fi
	$(call SUCCESS, Full cleaning completed.)
	$(Q)echo ""

lint: install
	$(call INFO, Running Flake8 ...)
	$(Q)$(CMD_FLAKE8)
	$(call SUCCESS, Flake8 completed.)
	$(call INFO, Running MyPy ...)
	$(Q)$(CMD_MYPY) $(MYPY_FLAGS)
	$(call SUCCESS, MyPy completed.)
	$(call SUCCESS, All lint checks passed.)

lint-strict: install
	$(call INFO, Running Flake8 ...)
	$(Q)$(CMD_FLAKE8)
	$(call INFO, Running MyPy in strict mode ...)
	$(Q)$(CMD_MYPY) --strict
	$(call SUCCESS, Strict lint checks passed.)

re: fclean build lint test