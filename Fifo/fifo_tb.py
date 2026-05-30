import cocotb
from cocotb.triggers import RisingEdge, FallingEdge
from cocotb.clock import Clock

from fifo_scoreboard import Fifo_scoreboard

import os
import random


@cocotb.test()
async def fifo_tb(dut):

    # ==============================================================
    # Test Initialization
    # ==============================================================

    dut._log.info("Starting FIFO Test")

    # Enable waveform dumping (if supported)
    os.environ["COCOTB_SIM_TRACE"] = "1"

    # Instantiate scoreboard / reference model
    fifo_sb = Fifo_scoreboard()

    # Create 100 MHz clock (10 ns period)
    clock = Clock(dut.clk, 10, unit="ns")
    cocotb.start_soon(clock.start())

    # ==============================================================
    # Reset DUT
    # ==============================================================

    dut.rst_n.value = 0
    dut.wr_en.value = 0
    dut.wr_data.value = 0
    dut.rd_en.value = 0

    # Hold reset for 10 cycles
    for _ in range(10):
        await RisingEdge(dut.clk)

    # Release reset
    dut.rst_n.value = 1

    # Allow DUT to stabilize
    for _ in range(10):
        await RisingEdge(dut.clk)

    # ==============================================================
    # TEST 1 : Sequential Write
    # Fill FIFO with values 0 -> 15
    # ==============================================================

    for i in range(16):
        wr_en = 1

        dut.wr_en.value = wr_en
        dut.rd_en.value = 0
        dut.wr_data.value = i

        fifo_sb.write_data(wr_en, i)

        await RisingEdge(dut.clk)

    # ==============================================================
    # TEST 2 : Sequential Read
    # Read back all FIFO entries
    # ==============================================================

    for i in range(16):
        rd_en = 1

        dut.wr_en.value = 0
        dut.rd_en.value = rd_en

        await RisingEdge(dut.clk)

        fifo_sb.check(dut, rd_en)

    # ==============================================================
    # TEST 3 : Write Followed by Immediate Read
    # ==============================================================

    for i in range(16):

        # -------------------------
        # Write
        # -------------------------

        wr_en = 1

        dut.wr_en.value = wr_en
        dut.rd_en.value = 0
        dut.wr_data.value = i

        fifo_sb.write_data(wr_en, i)

        await RisingEdge(dut.clk)

        # Wait half cycle
        await FallingEdge(dut.clk)

        # -------------------------
        # Read
        # -------------------------

        rd_en = 1

        dut.wr_en.value = 0
        dut.rd_en.value = rd_en

        await RisingEdge(dut.clk)

        fifo_sb.check(dut, rd_en)

    # ==============================================================
    # TEST 4 : Overflow Attempt
    # Write 20 entries into depth-16 FIFO
    # ==============================================================

    for i in range(20):

        wr_en = 1

        dut.wr_en.value = wr_en
        dut.rd_en.value = 0
        dut.wr_data.value = i

        fifo_sb.write_data(wr_en, i)

        await RisingEdge(dut.clk)

    # Read back contents

    for i in range(20):

        rd_en = 1

        dut.wr_en.value = 0
        dut.rd_en.value = rd_en

        await RisingEdge(dut.clk)

        fifo_sb.check(dut, rd_en)

    # ==============================================================
    # TEST 5 : Randomized Write + Immediate Read
    # ==============================================================

    for i in range(200):

        wr_en = 1

        dut.wr_en.value = wr_en
        dut.rd_en.value = 0

        wr_data = random.randint(0, 255)

        dut.wr_data.value = wr_data

        fifo_sb.write_data(wr_en, wr_data)

        await RisingEdge(dut.clk)
        await FallingEdge(dut.clk)

        rd_en = 1

        dut.wr_en.value = 0
        dut.rd_en.value = rd_en

        await RisingEdge(dut.clk)

        fifo_sb.check(dut, rd_en)

    # ==============================================================
    # TEST 6 : Reset During Operation
    # ==============================================================

    for i in range(200):

        if i % 10 == 0:

            # Assert reset mid-test
            dut.rst_n.value = 0

            await RisingEdge(dut.clk)

            dut.rst_n.value = 1

            fifo_sb.reset_model(dut.rst_n.value)

            await RisingEdge(dut.clk)

        else:

            wr_en = 1

            dut.wr_en.value = wr_en
            dut.rd_en.value = 0

            wr_data = i

            dut.wr_data.value = wr_data

            fifo_sb.write_data(wr_en, wr_data)

            await RisingEdge(dut.clk)

            rd_en = 1

            dut.wr_en.value = 0
            dut.rd_en.value = rd_en

            await RisingEdge(dut.clk)

            fifo_sb.check(dut, rd_en)

    # ==============================================================
    # TEST 7 : Simultaneous Read and Write
    # ==============================================================

    for i in range(20):

        wr_en = 1
        rd_en = 1

        wr_data = random.randint(0, 255)

        dut.wr_en.value = wr_en
        dut.rd_en.value = rd_en
        dut.wr_data.value = wr_data

        fifo_sb.check(dut, rd_en)
        fifo_sb.write_data(wr_en, wr_data)

        await RisingEdge(dut.clk)

    # ==============================================================
    # Final Scoreboard Summary
    # ==============================================================

    print(
        f"TEST COMPLETED: errors = {fifo_sb.errors}, "
        f"total = {fifo_sb.total}"
    )