package in.pocketpilot.app;

import android.app.Notification;
import android.os.Bundle;
import android.service.notification.NotificationListenerService;
import android.service.notification.StatusBarNotification;
import java.nio.charset.StandardCharsets;
import java.util.Arrays;
import java.util.HashSet;
import java.util.UUID;

public class PaymentListener extends NotificationListenerService {
    private static final HashSet<String> APPS = new HashSet<>(Arrays.asList(
        "com.phonepe.app", "com.google.android.apps.nbu.paisa.user",
        "net.one97.paytm", "in.org.npci.upiapp"));

    @Override public void onNotificationPosted(StatusBarNotification sbn) {
        if (sbn == null || !PaymentStore.enabled(this) || !APPS.contains(sbn.getPackageName())) return;
        Notification notification = sbn.getNotification();
        if (notification == null || (notification.flags & Notification.FLAG_GROUP_SUMMARY) != 0) return;
        Bundle extras = notification.extras;
        if (extras == null) return;
        String title = String.valueOf(extras.getCharSequence(Notification.EXTRA_TITLE, ""));
        String text = String.valueOf(extras.getCharSequence(Notification.EXTRA_TEXT, ""))
            + "\n" + String.valueOf(extras.getCharSequence(Notification.EXTRA_BIG_TEXT, ""));
        PaymentParser.Payment payment = PaymentParser.parse(title, text);
        if (payment == null) return;
            String id = "upi-" + UUID.nameUUIDFromBytes(
                (sbn.getPackageName() + "|" + sbn.getKey() + "|" + sbn.getPostTime() + "|" + payment.paise)
                    .getBytes(StandardCharsets.UTF_8));
            PaymentStore.add(this, id, sbn.getKey(), payment.merchant, payment.paise,
                sbn.getPostTime(), notification.when);
    }
}
