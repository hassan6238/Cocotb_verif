from collections import deque


class Fifo_scoreboard:
    def __init__(self):
        self.errors = 0
        self.total = 0
        self.q = deque()

    # ------------------------------------------------------------
    # RESET MODEL
    # ------------------------------------------------------------
    def reset_model(self, rst_n):
        if rst_n == 0:
            self.q.clear()

    # ------------------------------------------------------------
    # STATUS CHECKS
    # ------------------------------------------------------------
    def is_full(self):
        return len(self.q) >= 16

    def is_empty(self):
        return len(self.q) == 0

    # ------------------------------------------------------------
    # WRITE OPERATION (REFERENCE MODEL)
    # ------------------------------------------------------------
    def write_data(self, wr_en, wr_data):
        if not self.is_full() and wr_en:
            self.q.append(wr_data)

    # ------------------------------------------------------------
    # READ OPERATION (REFERENCE MODEL)
    # ------------------------------------------------------------
    def read_data(self, rd_en):
        if not self.is_empty() and rd_en:
            return self.q.popleft()

    # ------------------------------------------------------------
    # COMPARE DUT vs REFERENCE MODEL
    # ------------------------------------------------------------
    def check(self, dut, rd_en):
        self.total += 1

        expected = self.read_data(rd_en)
        actual = dut.rd_data.value

        if expected != actual and (not self.is_empty()):
            self.errors += 1
            raise AssertionError(
                f"empty={self.is_empty()}, rd_en={rd_en}, "
                f"expected value = P{expected}, got={actual}"
            )