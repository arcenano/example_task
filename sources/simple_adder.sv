`timescale 1ns/1ps
module simple_adder (
    input wire clk,
    input wire [7:0] a,
    input wire [7:0] b,
    output reg [7:0] sum
);
    always @(posedge clk) begin
        // TODO: replace placeholder with registered sum of a and b
        sum <= 8'd0;
    end
endmodule
