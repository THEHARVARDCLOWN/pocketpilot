package in.pocketpilot.app;

public class PaymentHistoryTest {
    private static final long T = 1_800_000_000_000L, SECOND = 1000, HOUR = 3_600_000;
    private static void check(boolean condition, String message) {
        if (!condition) throw new AssertionError(message);
    }
    private static PaymentHistory first() {
        PaymentHistory h = new PaymentHistory();
        check(h.record("gpay|1", 9000, "Ravi", T, T), "first alert is new");
        return h;
    }
    public static void main(String[] args) {
        // Same payment
        check(!first().record("gpay|1", 9000, "Ravi", T + 5 * SECOND, T + 5 * SECOND), "quick update");
        check(!first().record("gpay|1", 9000, "Ravi", T + 5 * HOUR, T), "late re-post with original time");
        check(!first().record("gpay|1", 9000, "UPI payment", T + SECOND, 0), "update without a name");
        PaymentHistory h = new PaymentHistory();
        h.record("gpay|1", 9000, "UPI payment", T, 0);
        check(!h.record("gpay|1", 9000, "Ravi", T + SECOND, 0), "update adds a name");
        check(h.record("gpay|1", 9000, "Asha", T + 2 * SECOND, 0), "added name is remembered");
        h = PaymentHistory.load(first().save());
        check(!h.record("gpay|1", 9000, "Ravi", T + SECOND, 0), "remembered after restart");

        // Different payments
        check(first().record("gpay|1", 9000, "Ravi", T + 2 * HOUR, T + 2 * HOUR), "same payment repeated later");
        check(first().record("gpay|2", 9000, "Ravi", T + SECOND, T + SECOND), "separate alert");
        check(first().record("gpay|1", 9500, "Ravi", T + SECOND, T + SECOND), "different amount");
        check(first().record("gpay|1", 9000, "Asha", T + SECOND, T + SECOND), "different merchant");
        check(first().record("gpay|1", 9000, "Ravi", T + 2 * HOUR, 0), "no app time, outside window");

        // Storage
        check(PaymentHistory.load("").save().isEmpty(), "empty history");
        check(PaymentHistory.load("bad\nk\tx\t1\t1\tRavi\n").save().isEmpty(), "damaged lines skipped");
        h = new PaymentHistory();
        for (int i = 0; i < 500; i++) h.record("k" + i, 100, "A\tB\nC", T, T);
        check(h.save().split("\n").length == 200, "history is bounded");
        System.out.println("Payment history checks passed");
    }
}
