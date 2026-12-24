package in.pocketpilot.app;

public class PaymentParserTest {
    private static int failures = 0;

    private static void pays(String title, String text, long paise, String merchant) {
        PaymentParser.Payment p = PaymentParser.parse(title, text);
        if (p == null || p.paise != paise || !p.merchant.equals(merchant))
            fail(title, text, p, paise + " / " + merchant);
    }
    private static void ignores(String title, String text) {
        PaymentParser.Payment p = PaymentParser.parse(title, text);
        if (p != null) fail(title, text, p, "ignored");
    }
    private static void fail(String title, String text, PaymentParser.Payment p, String expected) {
        failures++;
        System.out.println("FAIL " + title + " | " + text + "\n  expected " + expected
            + ", got " + (p == null ? "ignored" : p.paise + " / " + p.merchant));
    }

    public static void main(String[] args) {
        // Amounts and merchants
        pays("Google Pay", "You paid ₹125.50 to Cafe Junction", 12550, "Cafe Junction");
        pays("Book Corner", "Payment successful: Rs. 1,200", 120000, "Book Corner");
        pays("PhonePe", "Sent Rs.90 to Ravi", 9000, "Ravi");
        pays("Ravi", "You sent ₹90", 9000, "Ravi");
        pays("Paid to Ravi", "₹90", 9000, "Ravi");
        pays("₹90 paid", "To: Cafe Junction", 9000, "Cafe Junction");
        pays("Payment successful", "₹90 to Cafe Junction", 9000, "Cafe Junction");
        pays("Paytm", "Paid Rs.60 to 7-Eleven", 6000, "7-Eleven");
        pays("Paytm", "Rs.60 paid successfully to Cafe 24", 6000, "Cafe 24");
        pays("Google Pay", "You paid ₹125 to Cafe Junction using UPI", 12500, "Cafe Junction");
        pays("Google Pay", "You paid ₹125 to Salt and Pepper", 12500, "Salt and Pepper");
        pays("Google Pay", "Paid Rs. 40 to Dr. Rao. Ref 1234", 4000, "Dr. Rao");
        pays("PhonePe", "Payment of ₹90 to Cafe Junction is successful", 9000, "Cafe Junction");
        pays("PhonePe", "Paid ₹90 to 9876543210", 9000, "UPI payment");
        pays("PhonePe", "Paid ₹90 to ravi@upi", 9000, "UPI payment");
        // The listener joins short and expanded text with a line break.
        pays("Google Pay", "You paid ₹125 to Cafe Junction\nYou paid ₹125 to Cafe Junction", 12500, "Cafe Junction");
        pays("Google Pay", "You paid ₹125 to Cafe Junction\n", 12500, "Cafe Junction");

        // Bank-style wording
        pays("BHIM", "Rs.250 debited from A/c XX12 and credited to Book Corner", 25000, "Book Corner");
        pays("BHIM", "Your A/c XX12 is debited for Rs 250 to Book Corner on 12-12-26. Avl Bal Rs 5,000", 25000, "Book Corner");
        pays("BHIM", "Avl Bal Rs 5,000. Rs 250 debited to Book Corner", 25000, "Book Corner");
        pays("BHIM", "Sent Rs.90 from HDFC Bank A/C x1234 to RAVI on 12/12", 9000, "RAVI");

        // Cashback and offers beside a real payment
        pays("PhonePe", "Paid ₹90 to Ravi. Cashback of ₹5 received", 9000, "Ravi");
        pays("PhonePe", "You received ₹5 cashback! Paid ₹90 to Ravi", 9000, "Ravi");
        pays("PhonePe", "Paid ₹90 to Ravi and received ₹5 cashback", 9000, "Ravi");
        pays("PhonePe", "Paid ₹90 to Ravi. Get ₹50 off your next bill", 9000, "Ravi");

        // Not outgoing payments
        ignores("PhonePe", "Get Rs.50 off when bills are paid today");
        ignores("PhonePe", "Cashback of ₹5 received");
        ignores("PhonePe", "Get ₹50 cashback after you have paid ₹200");
        ignores("Payment received", "You received ₹500");
        ignores("Google Pay", "Ravi paid you ₹500");
        ignores("Ravi", "Sent ₹500 to you");
        ignores("Google Pay", "₹500 paid by Ravi");
        ignores("BHIM", "Rs 500 credited to A/c XX12, debited from Ravi");
        ignores("BHIM", "Rs 500 credited to your account");
        ignores("UPI", "Payment request for ₹90");
        ignores("Google Pay", "Ravi requested ₹90");
        ignores("UPI", "Payment failed ₹45");
        ignores("UPI", "Payment of ₹45 declined");
        ignores("UPI", "Payment of ₹45 to Ravi is pending");
        ignores("PhonePe", "Payment of ₹450 is due tomorrow");
        ignores("Paytm", "Your account will be debited for ₹99");
        ignores("Paytm", "Refund: ₹90 paid to Ravi was reversed");
        ignores("UPI", "OTP 123456");
        ignores("UPI", "OTP for payment of ₹90 is 123456");
        ignores("UPI", "You paid ₹0");
        ignores("null", "null");

        if (failures > 0) throw new AssertionError(failures + " parser checks failed");
        System.out.println("Payment parser checks passed");
    }
}
