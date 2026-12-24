module digital_controller (
    input wire reset,
    input wire enable,
    input wire input_a,
    input wire input_b,
    output wire output_y
);

assign output_y = (~reset) & enable & input_a & input_b;

endmodule
