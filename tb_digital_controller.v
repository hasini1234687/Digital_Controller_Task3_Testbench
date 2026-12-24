Complete Verilog testbench code


`timescale 1ns/1ps

module tb_digital_controller;

reg reset;
reg enable;
reg input_a;
reg input_b;

wire output_y;

reg expected_output;

integer pass_count = 0;
integer fail_count = 0;
integer i;

reg [4:0] test_vectors [0:15];

digital_controller dut (
    .reset(reset),
    .enable(enable),
    .input_a(input_a),
    .input_b(input_b),
    .output_y(output_y)
);

task check_result;
    input expected;
    begin
        #5;
        if (output_y === expected) begin
            $display("PASS: Expected=%b Observed=%b",
                     expected, output_y);
            pass_count = pass_count + 1;
        end
        else begin
            $display("FAIL: Expected=%b Observed=%b",
                     expected, output_y);
            fail_count = fail_count + 1;
        end
    end
endtask

initial begin

    $dumpfile("digital_controller.vcd");
    $dumpvars(0, tb_digital_controller);

    test_vectors[0]  = 5'b00000;
    test_vectors[1]  = 5'b00010;
    test_vectors[2]  = 5'b00100;
    test_vectors[3]  = 5'b00110;
    test_vectors[4]  = 5'b01000;
    test_vectors[5]  = 5'b01010;
    test_vectors[6]  = 5'b01100;
    test_vectors[7]  = 5'b01111;
    test_vectors[8]  = 5'b10000;
    test_vectors[9]  = 5'b10010;
    test_vectors[10] = 5'b10100;
    test_vectors[11] = 5'b10110;
    test_vectors[12] = 5'b11000;
    test_vectors[13] = 5'b11010;
    test_vectors[14] = 5'b11100;
    test_vectors[15] = 5'b11110;

    for (i = 0; i < 16; i = i + 1) begin
        {reset, enable, input_a, input_b, expected_output}
        = test_vectors[i];

        check_result(expected_output);
    end

    // Missing input test
    reset = 0;
    enable = 1;
    input_a = 1'bx;
    input_b = 1;

    $display("Missing Input Test");
    check_result(1'bx);

    // Invalid reset test
    reset = 1'bx;
    enable = 1;
    input_a = 1;
    input_b = 1;

    $display("Invalid Reset Test");
    check_result(1'bx);

    $display("----------------------------");
    $display("SIMULATION SUMMARY");
    $display("PASS COUNT = %0d", pass_count);
    $display("FAIL COUNT = %0d", fail_count);
    $display("----------------------------");

    $finish;

end

endmodule
