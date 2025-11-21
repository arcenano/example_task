# Simple Adder Specification

## Interface
- `clk`: Rising-edge clock input
- `a[7:0]`: Unsigned 8-bit operand A
- `b[7:0]`: Unsigned 8-bit operand B
- `sum[7:0]`: Registered addition result

## Functional Requirements
1. On every rising edge of `clk`, capture the sum `a + b` into the output register `sum`.
2. Addition is unsigned; allow natural wrap-around on overflow (no saturation).
3. The design must be fully synchronous to `clk` and should not use asynchronous logic.
4. Reset is intentionally omitted—design must rely solely on clocked behavior.

## Timing
- Inputs `a` and `b` are assumed stable around the active clock edge.
- Output `sum` must update one cycle after the operands are driven.

## Deliverables
- Implement the RTL in `sources/simple_adder.sv`.
- Hidden verification is provided in `tests/test_simple_adder_hidden.py` and expects the above behavior.
