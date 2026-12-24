from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import HexColor
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import Paragraph
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from xml.sax.saxutils import escape

OUTPUT = 'outputs/PocketPilot-Product-Plan.pdf'
pdfmetrics.registerFont(TTFont('Segoe', 'C:/Windows/Fonts/segoeui.ttf'))
pdfmetrics.registerFont(TTFont('SegoeBold', 'C:/Windows/Fonts/segoeuib.ttf'))
pdfmetrics.registerFontFamily('Segoe', normal='Segoe', bold='SegoeBold')
document = canvas.Canvas(OUTPUT, pagesize=A4)
document.setTitle('PocketPilot - Product and Implementation Plan')
document.setAuthor('PocketPilot project specification')
width, height = A4
ink = HexColor('#18313A')
muted = HexColor('#49616A')
accent = HexColor('#007C78')
paper = HexColor('#F5F3ED')
body_style = ParagraphStyle('body', fontName='Segoe', fontSize=11, leading=16, textColor=ink)
small_style = ParagraphStyle('small', parent=body_style, fontSize=9.5, leading=14, textColor=muted)

pages = [
    ('01', 'Product brief', 'PocketPilot', 'Student budget coach | Product and implementation plan', [
        ('h', 'Purpose'),
        ('p', 'Help students understand small recurring expenses, plan weekly spending and build a savings habit. The core experience turns an available UPI payment notification into a reviewable expense card, then updates the budget after confirmation.'),
        ('h', 'Audience and context'),
        ('p', 'Primary users are students, including Grade 11-12 students. Design for quick interactions on a phone, irregular pocket money and small everyday purchases. Use INR as the initial demo currency.'),
        ('h', 'Product goals'),
        ('p', 'Show the amount available to spend, savings progress and upcoming commitments. Make expense entry fast. Provide practical weekly nudges and a purchase preview that explains the effect on the savings goal.'),
        ('h', 'Decisions and assumptions'),
        ('p', 'Confirmed direction includes first-run name and aim entry, theme selection, UPI notification logging, a card-swiping sorter, AI coaching and regional art themes. The user removed the 90-minute build constraint.'),
        ('p', 'Proposed defaults include an Android-first app, four editable categories and a fourth category selected by tap. Treat the name PocketPilot, INR and the detailed gesture mapping as working choices.'),
    ]),
    ('02', 'Onboarding and screens', 'First launch', 'A short setup leads directly to the budget dashboard.', [
        ('h', 'Onboarding flow'),
        ('p', '1. Enter a display name. Allow a nickname. 2. Set an aim such as saving INR 500 for a book, with a target date. 3. Enter available money and recurring commitments for the selected period. 4. Preview and choose Tamil Nadu, Kerala or Neutral. 5. Explain optional notification access and offer setup or manual entry.'),
        ('p', 'Allow back navigation and editing. Persist completed setup locally. On later launches open the dashboard. Provide settings for name, goal, budget period and theme.'),
        ('h', 'Main screens'),
        ('p', '<b>Dashboard</b> - available-to-spend amount, days left, goal progress, recent expenses and one coaching suggestion.'),
        ('p', '<b>Swipe inbox</b> - pending expense cards with merchant, amount, date, source and suggested category. Include category buttons, Undo and an empty state.'),
        ('p', '<b>Transactions</b> - history with category and date filters, edit and delete. <b>Coach</b> - weekly insights and purchase preview. <b>Settings</b> - theme, notification preferences and data controls.'),
        ('h', 'Accessibility'),
        ('p', 'Offer buttons for every gesture, readable labels, screen-reader descriptions, scalable text, visible focus and reduced motion. Never encode a category or budget status using color alone.'),
    ]),
    ('03', 'Expense capture and sorting', 'Payment to card', 'Review each captured payment before it affects the budget.', [
        ('h', 'Android notification flow'),
        ('p', 'Offer opt-in notification access using Android notification listener support. Explain the access scope and let the student disable it. Process only supported payment notifications locally where possible. Availability and text vary by payment app and device.'),
        ('p', 'Extract amount, merchant, time and payment status when present. Ignore unrelated messages and avoid retaining raw notification text or OTPs. Handle repeated notifications, failed payments, incoming transfers and refunds separately. Unclear events go to review.'),
        ('h', 'Card interaction'),
        ('p', 'Show one pending card with a hint of the next. While dragging, reveal the destination category. Commit after a deliberate gesture or explicit button press. Save once, refresh totals and offer Undo. Let users edit the suggestion before saving.'),
        ('p', 'Proposed mapping - left: Food; right: Shopping; up: Transport; tap: Other. The original request specified up, left and right for four categories. Confirm this mapping with the user during design; down can be an optional fourth gesture.'),
        ('h', 'Fallbacks'),
        ('p', 'Manual entry remains available when access is off or notifications lack details. The public web demo uses clearly labeled simulated payments. A browser cannot read Android payment notifications.'),
    ]),
    ('04', 'Regional art themes', 'Theme system', 'Regional artwork changes the visual treatment while data stays intact.', [
        ('h', 'Initial themes'),
        ('p', '<b>Tamil Nadu</b> - Kolam-inspired geometric linework and dotted patterns. Proposed colors include ivory, teal and yellow. Use restrained corner motifs and a progressive savings illustration.'),
        ('p', '<b>Kerala</b> - mural-inspired floral borders and warm ochre, red and green accents. Use original or licensed decorative artwork. Keep sacred figures out of transactional controls.'),
        ('p', '<b>Neutral</b> - plain, high-contrast surfaces with minimal decoration. Make this available from onboarding and settings.'),
        ('h', 'Technical contract'),
        ('p', 'Each theme package supplies an ID, display name, version, semantic colors, typography, spacing references, artwork assets, motion settings, preview and attribution. Components consume semantic tokens such as surface, text, accent and warning.'),
        ('p', 'Keep expense data, calculations, category identities and gesture behavior independent of themes. Switching themes applies immediately and persists locally. Bundle initial assets for offline use. New themes should require a package and validation, with no budget-logic changes.'),
        ('h', 'Cultural review'),
        ('p', 'Treat these as contemporary interpretations. Record artwork sources and licenses, seek regional artist review, and support Tamil and Malayalam text rendering when localized. Region and language are independent preferences.'),
    ]),
    ('05', 'Budget and AI behavior', 'Grounded coaching', 'Calculate financial values deterministically and explain them clearly.', [
        ('h', 'Budget model'),
        ('p', 'Store amounts in integer paise. For a chosen period, available-to-spend equals starting funds plus recorded income minus confirmed expenses, reserved upcoming commitments and the savings reserve. Avoid counting a paid commitment twice. Show negative balances clearly.'),
        ('p', 'Track goal target, saved amount and deadline. Calculate daily allowance from available-to-spend and remaining days, with an explicit end-of-period state. Distinguish a savings reserve from money actually saved.'),
        ('h', 'AI responsibilities'),
        ('p', 'Suggest categories for unfamiliar merchants, summarize recurring spending and explain a purchase scenario. Begin with local merchant rules and transparent calculations. Where a suitable model is available, use it for language interpretation and explanations. Label rule-based fallback behavior accurately.'),
        ('p', 'For a purchase preview, calculate the current allowance and the allowance after the proposed cost. Present the effect on the goal and a practical adjustment. The preview must not create an expense until the student confirms a real purchase.'),
        ('h', 'Cost and privacy'),
        ('p', 'Target zero paid services for the prototype. Prefer local processing. Avoid sending raw notifications or personal financial details to external models. Any future provider must support the intended age group and data use. Gemini API terms exclude apps likely to be accessed by under-18s.'),
    ]),
    ('06', 'Implementation plan', 'Build in stages', 'A native Android experience plus a browser-accessible demonstration.', [
        ('h', 'Suggested stack'),
        ('p', 'Android - Kotlin and Jetpack Compose. Local persistence - Room for expenses, goals and budget periods. Preferences - local settings storage. Web demo - React with simulated notifications and equivalent budget calculations. These are recommendations, not fixed requirements.'),
        ('h', 'Core data records'),
        ('p', 'Profile: display name, theme ID and language. Goal: title, target amount, saved amount and deadline. Budget period: dates, starting funds and commitments. Expense: ID, amount, merchant, timestamp, category, source and review status. Pending payment: candidate details and duplicate status. Category: stable ID and label.'),
        ('h', 'Delivery sequence'),
        ('p', '1. Build onboarding, local data and deterministic budget calculations. 2. Add manual expenses and the swipe inbox. 3. Integrate consent-based Android notification capture and review. 4. Implement theme packages and both regional themes. 5. Add coaching and purchase preview. 6. Build the public demo and validate end-to-end flows.'),
        ('h', 'Acceptance checks'),
        ('p', 'A new user can save a name, aim and theme. A sample payment becomes one confirmed expense. All four categories are reachable without swiping. Undo restores totals. Theme changes preserve data. Missing, duplicate, failed and refunded payments are handled. Budget calculations have boundary tests.'),
    ]),
    ('07', 'Demo and handoff', 'AI build brief', 'Use this page with the full specification when starting implementation.', [
        ('h', 'Demo story'),
        ('p', 'A student enters their name and a goal to save INR 500, chooses Tamil Nadu and opens the dashboard. A simulated INR 85 canteen payment appears. They swipe left to Food, confirm and see the allowance update. The coach explains the impact. They switch to Kerala and preview a larger purchase.'),
        ('h', 'Hackathon alignment'),
        ('p', 'The supplied EC1 brief describes student overspending on small recurring costs and a savings habit. The rubric awards problem understanding 15, innovation 20, AI and technology 20, prototype quality 20, design and UX 10, research and evidence 10, and pitch 5. Use genuine student feedback with sample size and limitations.'),
        ('p', 'The slides list two registered Grade 11 or 12 students, a public prototype without login, a PDF, AI and development log, and a 60-90 second pitch video. Check current organizer requirements before submission. No build-time limit is assumed in this plan.'),
        ('h', 'Prompt for a coding assistant'),
        ('p', 'Build PocketPilot using this specification. Start with the Android onboarding and budget foundation, then implement the reviewable payment inbox, accessible category sorter and theme system. Use synthetic data in demos. Keep the prototype free of paid dependencies. Explain assumptions, test each stage and document how to run it.'),
        ('h', 'Reference notes'),
        ('s', 'Art references: IGNCA Kolam inventory (ignca.gov.in/ICH/ich_detail/ich00008.pdf); Kerala Tourism mural overview (keralatourism.org/shopping-options/shop-mural-paintings-kerala/8/). Platform reference: developer.android.com/reference/android/service/notification/NotificationListenerService. API age and data terms: aistudio.google.com/docs/terms.'),
    ]),
]

pages.extend([
    ('08', 'Layout specification', 'Dashboard layout', 'Final design direction | Mobile first, with a compact desktop adaptation.', [
        ('h', 'Mobile dashboard'),
        ('p', 'Use a single column. Place the greeting and theme/settings entry at the top. Follow with the available-to-spend hero, savings progress, a weekly spending summary and recent expenses. Show the pending count beside the inbox entry.'),
        ('p', 'Keep bottom navigation visible with Home, Inbox, Coach and History. Place Add expense near the hero. Let the content scroll above navigation. Keep amounts and labels on a quiet surface with decorative artwork at the edges.'),
    ]),
    ('09', 'Interaction layout', 'Swipe and setup', 'Screen hierarchy and interaction decisions for implementation.', [
        ('h', 'First launch'),
        ('p', 'Use four short steps with a progress indicator. Step 1 collects the display name. Step 2 collects the savings aim, target date and budget. Step 3 shows theme previews. Step 4 explains optional notification access and opens Home. Provide Back and Continue; allow skipping notification access.'),
        ('h', 'Swipe inbox'),
        ('p', 'Place a pending count above a centered card stack. Put the amount first, merchant and date below, then the suggested category. Show Left: Food, Right: Shopping and Up: Transport as labeled cues during drag. Provide an Other button and category buttons for all four choices.'),
        ('p', 'Use a bounded drag threshold and return the card to center if released early. Save only on deliberate selection. Show Undo after saving. Tap the card for details and editing. Keep the next card visible behind the active card.'),
        ('h', 'Coach, history and settings'),
        ('p', 'Coach opens with a weekly insight, then a purchase amount input and calculated preview. History uses a date-grouped list with filters. Settings contains profile, goals, theme and notification preferences. Use full-width sheets on narrow screens.'),
        ('h', 'Responsive rules'),
        ('p', 'On wider screens, move navigation to a side rail and arrange the dashboard in two columns. Keep the hero and savings on the left, insights and recent activity on the right. Cap the content width around 1120 CSS pixels. Preserve the mobile reading order.'),
    ]),
    ('10', 'Asset specifications', 'Asset ratios', 'Recommended masters and export dimensions | Ratios are width to height.', [
        ('h', 'Export guide'),
        ('s', '<b>Theme preview</b> - 4:3, 1200 x 900 px master; 800 x 600 px display export. Show a representative dashboard crop.'),
        ('s', '<b>Onboarding illustration</b> - 4:3, 1200 x 900 px. Keep important details within the central 80% for flexible cropping.'),
        ('s', '<b>Savings motif</b> - 1:1, 512 x 512 px or vector. Keep the full motif visible and animate its lines where supported.'),
        ('s', '<b>Repeating pattern tile</b> - 1:1, 512 x 512 px or vector. Match opposite edges for seamless repetition.'),
        ('s', '<b>Decorative border</b> - 4:1, 1600 x 400 px master or vector. Use a stretchable center and fixed corners where appropriate.'),
        ('s', '<b>Category icons</b> - 1:1, 24 x 24 dp display size; provide vector masters. Maintain consistent stroke and recognizable shapes.'),
        ('s', '<b>App icon artwork</b> - 1:1, 1024 x 1024 px master. Keep the mark centered; export platform-specific icon layers and check cropping.'),
        ('h', 'Layout sizing'),
        ('p', 'Use flexible UI cards with 16-20 dp padding. A swipe card may start near 4:5 on a typical phone, with a content-driven height for larger text. Never bake amounts, labels or buttons into artwork. Use vector assets for linework and optimized WebP or PNG for detailed raster art.'),
        ('p', 'Supply transparent artwork where layering is needed. Export raster assets at appropriate device densities and validate on small screens. Respect reduced-motion settings and check contrast in every theme.'),
    ]),
])


def draw_dashboard_wireframes(bottom):
    phone_width, phone_height = 174, 300
    base = max(60, bottom - phone_height - 22)
    if base + phone_height > bottom - 8:
        raise ValueError('Insufficient space for dashboard wireframes')
    for left, caption, mode in [(68, 'Home', 'home'), (300, 'Inbox', 'inbox')]:
        document.setStrokeColor(muted)
        document.setFillColor(HexColor('#FFFFFF'))
        document.roundRect(left, base, phone_width, phone_height, 12, fill=1, stroke=1)
        document.setFillColor(ink)
        document.setFont('SegoeBold', 10)
        document.drawString(left + 12, base + 278, caption)
        if mode == 'home':
            blocks = [(230, 35, 'Greeting'), (166, 56, 'Available to spend'),
                      (119, 39, 'Savings progress'), (72, 39, 'Weekly spending'),
                      (30, 34, 'Recent expenses')]
        else:
            blocks = [(236, 29, 'Pending count'), (84, 142, 'Expense card'),
                      (37, 39, 'Category buttons')]
        for offset, block_height, label in blocks:
            document.setFillColor(HexColor('#D8EAE6') if offset == 166 else paper)
            document.roundRect(left + 10, base + offset, phone_width - 20, block_height, 5, fill=1, stroke=0)
            document.setFillColor(ink)
            document.setFont('Segoe', 8)
            document.drawString(left + 16, base + offset + block_height - 14, label)
        if mode == 'inbox':
            document.drawString(left + 18, base + 176, 'INR 85')
            document.drawString(left + 18, base + 161, 'Campus Canteen')
            document.drawString(left + 18, base + 146, 'Suggested: Food')
            document.drawString(left + 18, base + 122, 'Left / Right / Up')
        document.setFillColor(accent)
        document.rect(left + 10, base + 8, phone_width - 20, 2, fill=1, stroke=0)
    document.setFillColor(muted)
    document.setFont('Segoe', 9)
    document.drawString(68, base - 15, 'Schematic views - content order, not fixed dimensions.')


for page_number, (index, label, title, subtitle, sections) in enumerate(pages):
    document.setFillColor(paper)
    document.rect(0, 0, width, height, fill=1, stroke=0)
    document.setFillColor(accent)
    document.rect(0, height - 8, width, 8, fill=1, stroke=0)
    document.setFont('SegoeBold', 10)
    document.drawString(46, height - 43, 'POCKETPILOT  /  PRODUCT SPECIFICATION')
    document.setFillColor(muted)
    document.drawRightString(width - 46, height - 43, index + '  /  ' + label.upper())
    document.setFillColor(ink)
    document.setFont('SegoeBold', 30)
    document.drawString(46, height - 96, title)
    subtitle_paragraph = Paragraph(escape(subtitle), small_style)
    _, subtitle_height = subtitle_paragraph.wrap(width - 92, 50)
    subtitle_paragraph.drawOn(document, 46, height - 108 - subtitle_height)
    cursor = height - 143 - max(0, subtitle_height - 14)
    for kind, content in sections:
        if kind == 'h':
            cursor -= 9
            document.setFont('SegoeBold', 15)
            document.setFillColor(accent)
            document.drawString(46, cursor - 15, content)
            cursor -= 24
        else:
            paragraph = Paragraph(content, small_style if kind == 's' else body_style)
            _, block_height = paragraph.wrap(width - 92, height)
            paragraph.drawOn(document, 46, cursor - block_height)
            cursor -= block_height + 8
    if index == '08':
        draw_dashboard_wireframes(cursor)
    if cursor < 51:
        raise ValueError(f'Page {index} overflow: {cursor}')
    document.setStrokeColor(HexColor('#C8D2D0'))
    document.line(46, 40, width - 46, 40)
    document.setFillColor(muted)
    document.setFont('Segoe', 9)
    document.drawString(46, 25, 'PocketPilot  |  Planning document  |  v1.0')
    document.drawRightString(width - 46, 25, str(page_number + 1))
    document.showPage()
document.save()
