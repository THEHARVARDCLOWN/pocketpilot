package in.pocketpilot.app;

import java.nio.charset.StandardCharsets;
import java.util.ArrayList;
import java.util.List;
import java.util.UUID;

/**
 * Remembers recent payment alerts so an updated or re-posted alert counts once.
 * Payment apps may reuse a notification key for a new payment, so the key alone is not enough.
 */
final class PaymentHistory {
    static final String UNNAMED = "UPI payment";
    /** Short on purpose: a missed payment is harder to notice than a duplicate in the inbox. */
    static final long REPOST_WINDOW_MS = 60_000;
    private static final int LIMIT = 200;

    private static final class Entry {
        String key, merchant;
        long paise, posted, when;
    }
    private final List<Entry> entries = new ArrayList<>();

    /** Reads the text written by {@link #save()}. Unreadable lines are skipped. */
    static PaymentHistory load(String saved) {
        PaymentHistory history = new PaymentHistory();
        for (String line : saved.split("\n")) {
            String[] parts = line.split("\t", 5);
            if (parts.length != 5) continue;
            try {
                Entry entry = new Entry();
                entry.key = parts[0];
                entry.paise = Long.parseLong(parts[1]);
                entry.posted = Long.parseLong(parts[2]);
                entry.when = Long.parseLong(parts[3]);
                entry.merchant = parts[4];
                history.entries.add(entry);
            } catch (NumberFormatException ignored) { }
        }
        return history;
    }

    String save() {
        StringBuilder text = new StringBuilder();
        for (Entry e : entries)
            text.append(e.key).append('\t').append(e.paise).append('\t').append(e.posted).append('\t')
                .append(e.when).append('\t').append(e.merchant).append('\n');
        return text.toString();
    }

    /**
     * Records an alert and returns true if it is a new payment.
     * @param posted when Android posted the alert
     * @param when the time the payment app put on the alert, or 0
     */
    boolean record(String notificationKey, long paise, String merchant, long posted, long when) {
        String key = UUID.nameUUIDFromBytes(notificationKey.getBytes(StandardCharsets.UTF_8)).toString();
        String name = merchant.replaceAll("\\s+", " ");
        for (int i = entries.size() - 1; i >= 0; i--) {
            Entry e = entries.get(i);
            if (!e.key.equals(key) || e.paise != paise) continue;
            if (!e.merchant.equals(name) && !e.merchant.equals(UNNAMED) && !name.equals(UNNAMED)) continue;
            boolean sameTime = when > 0 && when == e.when;
            if (!sameTime && Math.abs(posted - e.posted) > REPOST_WINDOW_MS) continue;
            // Follow the latest update, keeping a name once one is known.
            entries.remove(i);
            e.posted = posted;
            e.when = when;
            if (!name.equals(UNNAMED)) e.merchant = name;
            entries.add(e);
            return false;
        }
        Entry e = new Entry();
        e.key = key; e.paise = paise; e.merchant = name; e.posted = posted; e.when = when;
        entries.add(e);
        while (entries.size() > LIMIT) entries.remove(0);
        return true;
    }
}
