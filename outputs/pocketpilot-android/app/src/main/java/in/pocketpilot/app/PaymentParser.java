package in.pocketpilot.app;

import java.math.BigDecimal;
import java.util.regex.Matcher;
import java.util.regex.Pattern;

/** Finds a completed outgoing payment in notification text. Unclear alerts are ignored. */
final class PaymentParser {
    // A rupee amount, unless it is an account balance.
    private static final String AMOUNT =
        "(?<!\\bbal(?:ance)?[^0-9]{0,6})(?:₹|(?<!\\p{L})(?:INR|Rs\\.?))\\s*([0-9][0-9,]*(?:\\.[0-9]{1,2})?)";
    private static final String GAP = "[^₹]{0,60}?";

    private static final Pattern HAS_AMOUNT = regex(AMOUNT);
    // The amount must belong to the payment wording, so "Rs.50 off when bills are paid" does not match.
    private static final Pattern OUTGOING = regex(
        "\\b(?:paid|sent|transferred|spent|payment of)\\s+(?:successfully\\s+)?" + AMOUNT
        + "|\\b(?:(?:paid|sent|transferred|payment) to|debited|payment (?:is |was )?successful)\\b" + GAP + AMOUNT
        + "|" + AMOUNT + "\\s+(?:(?:has been|is|was)\\s+)?(?:successfully\\s+)?"
        + "(?:paid|sent|transferred|spent|payment (?:to|successful|completed))\\b"
        + "|" + AMOUNT + GAP + "\\bdebited\\b");

    private static final Pattern NOT_COMPLETED = regex(
        "\\b(?:refund(?:ed)?|reversed|(?<!not )request(?:ed|s)?|otp|failed|declined|unsuccessful|pending|processing|due)\\b"
        + "|\\b(?:will|to|can|shall) be (?:auto[- ]?)?(?:debited|paid|sent|transferred)\\b"
        + "|\\bnot (?:been )?(?:debited|paid|sent|transferred)\\b");
    private static final Pattern INCOMING = regex(
        "\\breceived\\b(?! by\\b)|\\b(?:paid|sent) you\\b|\\bto you\\b"
        + "|\\bto your (?:a/?c|account|bank|wallet)\\b"
        + "|\\b(?:paid|sent) by (?!you\\b|upi\\b|card\\b|\\S+ (?:bank|card)\\b)");
    private static final Pattern CREDITED = regex("\\bcredited\\b");
    private static final Pattern DEBIT_WORD = regex("\\b(?:debited|paid|sent|transferred)\\b");

    // Sentence ends, leaving "Rs. 90" and "Dr. Rao" intact.
    private static final Pattern SENTENCE_END = regex(
        "[!;\\n]+|(?<!\\b(?:Rs|Mr|Mrs|Ms|Dr|St|Sri|Shri|\\p{L}))\\.\\s+");
    private static final Pattern CASHBACK = regex(
        "(?:\\band\\s+)?(?:\\b(?:earned|received|won|got|get)\\s+)?(?:an?\\s+)?(?:" + AMOUNT + "\\s+)?"
        + "\\b(?:cashback|scratch card|reward points)\\b");
    private static final Pattern PROMOTION = regex("^\\s*(?:get|win|earn|save|flat|enjoy)\\b");

    private static final Pattern RECIPIENT = regex(
        "\\bto:?\\s+(?!(?:you|your|a/?c|account|vpa|bank|view|know|see|check|claim|pay|get|report|block|avoid|earn|win)\\b)"
        + "([\\p{L}\\p{N}][\\p{L}\\p{M}\\p{N} .&'’-]{0,59}?)\\s*"
        + "(?=[,:()\\n₹]|$|\\s(?:INR|Rs)\\b|\\s-\\s"
        + "|\\s(?:using|via|through|successful|successfully|ref|upi ref)\\b"
        + "|\\s(?:is|was|has been)\\s(?:successful|completed|debited|paid|sent)"
        + "|\\s(?:on|at)\\s[0-9]|\\s(?:for|of)\\s(?:₹|INR|Rs)"
        + "|\\s(?:with|by)\\s(?:upi|card|your)\\b"
        + "|\\sfrom\\s(?:your|a/?c|account|\\S+ bank)\\b"
        + "|\\sand\\s(?:earned|received|won|got|credited|debited)\\b)");
    private static final Pattern GENERIC_TITLE = regex(
        "payment|debit|google pay|phonepe|paytm|@"
        + "|\\b(?:upi|paid|gpay|bhim|sent|money|transaction|transfer|transferred|successful|bank|alert)\\b");

    static final class Payment {
        final long paise;
        final String merchant;
        Payment(long paise, String merchant) { this.paise = paise; this.merchant = merchant; }
    }

    static Payment parse(String title, String message) {
        String text = withoutOffers(title + "\n" + message);
        if (NOT_COMPLETED.matcher(text).find() || INCOMING.matcher(text).find()) return null;
        Matcher outgoing = OUTGOING.matcher(text);
        if (!outgoing.find() || creditedToUser(text)) return null;
        try {
            long paise = new BigDecimal(firstGroup(outgoing).replace(",", "")).movePointRight(2).longValueExact();
            if (paise <= 0 || paise > 10000000000L) return null;
            return new Payment(paise, merchant(title.trim(), text));
        } catch (ArithmeticException | NumberFormatException ignored) { return null; }
    }

    /** Drops cashback and promotional wording, which may sit beside a real payment. */
    private static String withoutOffers(String text) {
        StringBuilder kept = new StringBuilder();
        for (String sentence : SENTENCE_END.split(text)) {
            if (PROMOTION.matcher(sentence).find() && HAS_AMOUNT.matcher(sentence).find()) continue;
            Matcher cashback = CASHBACK.matcher(sentence);
            if (cashback.find()) {
                sentence = sentence.substring(0, cashback.start());
                if (!OUTGOING.matcher(sentence).find()) continue;
            }
            kept.append(sentence.trim()).append('\n');
        }
        return kept.toString();
    }

    /** "Debited ... credited to a shop" is outgoing. A credit with no earlier debit is incoming. */
    private static boolean creditedToUser(String text) {
        Matcher credited = CREDITED.matcher(text);
        if (!credited.find()) return false;
        Matcher debit = DEBIT_WORD.matcher(text);
        return !debit.find() || debit.start() > credited.start();
    }

    private static String merchant(String title, String text) {
        Matcher recipient = RECIPIENT.matcher(text);
        while (recipient.find()) {
            String name = recipient.group(1).trim();
            // Bare numbers are phone or account numbers.
            if (name.codePoints().anyMatch(Character::isLetter)) return name;
        }
        if (title.length() > 1 && title.length() <= 60 && !HAS_AMOUNT.matcher(title).find()
            && !GENERIC_TITLE.matcher(title).find()) return title;
        return PaymentHistory.UNNAMED;
    }

    private static String firstGroup(Matcher match) {
        for (int i = 1; i <= match.groupCount(); i++) if (match.group(i) != null) return match.group(i);
        throw new NumberFormatException();
    }

    private static Pattern regex(String pattern) {
        return Pattern.compile(pattern, Pattern.CASE_INSENSITIVE);
    }
}
