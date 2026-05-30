module fifo #(
    parameter DATA_WIDTH = 8,
    parameter DEPTH = 16,
    parameter ADDR_WIDTH = $clog2(DEPTH)
)(
    input  logic                  clk,
    input  logic                  rst_n,

    // write side
    input  logic                  wr_en,
    input  logic [DATA_WIDTH-1:0] wr_data,
    output logic                  full,

    // read side
    input  logic                  rd_en,
    output logic [DATA_WIDTH-1:0] rd_data,
    output logic                  empty
);

    logic [DATA_WIDTH-1:0] mem [DEPTH-1:0];

    logic [ADDR_WIDTH-1:0] wr_ptr;
    logic [ADDR_WIDTH-1:0] rd_ptr;
    logic [ADDR_WIDTH:0]   count;

    // FULL / EMPTY logic
    assign full  = (count == DEPTH);
    assign empty = (count == 0);

    // read output
    assign rd_data = mem[rd_ptr];

    // write + read logic
    always_ff @(posedge clk or negedge rst_n) begin
        if (!rst_n) begin
            wr_ptr <= 0;
            rd_ptr <= 0;
            count  <= 0;
        end 
        else begin

            // WRITE
            if (wr_en && !full) begin
                mem[wr_ptr] <= wr_data;
                wr_ptr <= wr_ptr + 1;
            end

            // READ
            if (rd_en && !empty) begin
                rd_ptr <= rd_ptr + 1;
            end



        end
    end

always_ff @(posedge clk or negedge rst_n) begin
    if (!rst_n) begin
        count <= 0;
    end
    else begin

        if (wr_en && !full ) begin
            // write only
            count <= count + 1;
        end
        else if (rd_en && !empty && !(wr_en && !full)) begin
            // read only
            count <= count - 1;
        end
        else begin
            // both or none
            count <= count;
        end

    end
end


endmodule