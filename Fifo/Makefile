# =========================
# cocotb Simulation Makefile
# =========================

# Select the simulator to use
# Options: icarus, verilator, questa, vcs, etc.
SIM ?= verilator

# Define the HDL language used for the DUT
# Use "verilog" for .v files, "systemverilog" for .sv files
TOPLEVEL_LANG ?= verilog

# Path to RTL design files (DUT)
# $(PWD) ensures current directory is used
VERILOG_SOURCES += $(PWD)/fifo.sv

# Name of the top-level Verilog/SystemVerilog module
# MUST exactly match: module mux_2_1;
TOPLEVEL = fifo

# Name of the Python test file (without .py extension)
# This should correspond to: mux_tb.py
MODULE = fifo_tb

# Enable VCD tracing for Verilator
EXTRA_ARGS += --trace --trace-structs

# Include cocotb's build system and simulator integration rules
include $(shell cocotb-config --makefiles)/Makefile.sim