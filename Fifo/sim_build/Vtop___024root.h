// Verilated -*- C++ -*-
// DESCRIPTION: Verilator output: Design internal header
// See Vtop.h for the primary calling header

#ifndef VERILATED_VTOP___024ROOT_H_
#define VERILATED_VTOP___024ROOT_H_  // guard

#include "verilated.h"


class Vtop__Syms;

class alignas(VL_CACHE_LINE_BYTES) Vtop___024root final {
  public:

    // DESIGN SPECIFIC STATE
    VL_IN8(clk,0,0);
    VL_IN8(rst_n,0,0);
    VL_IN8(wr_en,0,0);
    VL_IN8(wr_data,7,0);
    VL_OUT8(full,0,0);
    VL_IN8(rd_en,0,0);
    VL_OUT8(rd_data,7,0);
    VL_OUT8(empty,0,0);
    CData/*0:0*/ fifo__DOT__clk;
    CData/*0:0*/ fifo__DOT__rst_n;
    CData/*0:0*/ fifo__DOT__wr_en;
    CData/*7:0*/ fifo__DOT__wr_data;
    CData/*0:0*/ fifo__DOT__full;
    CData/*0:0*/ fifo__DOT__rd_en;
    CData/*7:0*/ fifo__DOT__rd_data;
    CData/*0:0*/ fifo__DOT__empty;
    CData/*3:0*/ fifo__DOT__wr_ptr;
    CData/*3:0*/ fifo__DOT__rd_ptr;
    CData/*4:0*/ fifo__DOT__count;
    CData/*0:0*/ __VstlFirstIteration;
    CData/*0:0*/ __VstlPhaseResult;
    CData/*0:0*/ __VicoFirstIteration;
    CData/*0:0*/ __VicoPhaseResult;
    CData/*0:0*/ __Vtrigprevexpr___TOP__fifo__DOT__clk__0;
    CData/*0:0*/ __Vtrigprevexpr___TOP__fifo__DOT__rst_n__0;
    CData/*0:0*/ __VactPhaseResult;
    CData/*0:0*/ __VnbaPhaseResult;
    IData/*31:0*/ __VactIterCount;
    VlUnpacked<CData/*7:0*/, 16> fifo__DOT__mem;
    VlUnpacked<QData/*63:0*/, 1> __VstlTriggered;
    VlUnpacked<QData/*63:0*/, 1> __VicoTriggered;
    VlUnpacked<QData/*63:0*/, 1> __VactTriggered;
    VlUnpacked<QData/*63:0*/, 1> __VnbaTriggered;

    // INTERNAL VARIABLES
    Vtop__Syms* vlSymsp;
    const char* vlNamep;

    // PARAMETERS
    static constexpr IData/*31:0*/ fifo__DOT__DATA_WIDTH = 8U;
    static constexpr IData/*31:0*/ fifo__DOT__DEPTH = 0x00000010U;
    static constexpr IData/*31:0*/ fifo__DOT__ADDR_WIDTH = 4U;

    // CONSTRUCTORS
    Vtop___024root(Vtop__Syms* symsp, const char* namep);
    ~Vtop___024root();
    VL_UNCOPYABLE(Vtop___024root);

    // INTERNAL METHODS
    void __Vconfigure(bool first);
};


#endif  // guard
