import cocotb
from cocotb.clock import Clock
from cocotb.triggers import RisingEdge

@cocotb.test()
async def test_addition(dut):
    clock = Clock(dut.clk, 10, units="ns")
    cocotb.start_soon(clock.start())
    
    await RisingEdge(dut.clk)
    dut.a.value = 5
    dut.b.value = 3
    await RisingEdge(dut.clk)
    await RisingEdge(dut.clk)
    assert dut.sum.value == 8, f"Expected 8, got {dut.sum.value}"

# ⚠️ CRITICAL: Every test needs this pytest wrapper
def test_simple_adder_hidden_runner():
    import os
    from pathlib import Path
    from cocotb_test.simulator import run
    
    sim = os.getenv("SIM", "icarus")
    proj_path = Path(__file__).resolve().parent.parent
    
    sources = [proj_path / "sources/simple_adder.sv"]  # Note: sources/ not rtl/
    
    run(
        verilog_sources=sources,
        toplevel="simple_adder",
        module="test_simple_adder_hidden",
        toplevel_lang="verilog",
        sim=sim,
        waves=False,
    )
