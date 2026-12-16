from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR


OUT = "Department_Event_Registration_System_Presentation.pptx"
W, H = 13.333, 7.5

NAVY = RGBColor(30, 78, 121)
GOLD = RGBColor(240, 162, 2)
TEAL = RGBColor(42, 157, 143)
INK = RGBColor(16, 42, 67)
BODY = RGBColor(51, 78, 104)
MUTED = RGBColor(123, 135, 148)
LINE = RGBColor(217, 226, 236)
BG = RGBColor(247, 249, 252)
PALE = RGBColor(232, 241, 248)
PALE_GOLD = RGBColor(255, 244, 214)
PALE_TEAL = RGBColor(231, 246, 243)
WHITE = RGBColor(255, 255, 255)


def box(slide, x, y, w, h, fill=WHITE, line=LINE, radius=True):
    shape = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE if radius else MSO_SHAPE.RECTANGLE,
        Inches(x), Inches(y), Inches(w), Inches(h),
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill
    shape.line.color.rgb = line
    shape.line.width = Pt(0.8)
    return shape


def text(slide, value, x, y, w, h, size=16, color=BODY, bold=False, align=None):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.clear()
    tf.word_wrap = True
    tf.margin_left = Inches(0.04)
    tf.margin_right = Inches(0.04)
    tf.margin_top = Inches(0.02)
    tf.margin_bottom = Inches(0.02)
    p = tf.paragraphs[0]
    p.text = value
    p.font.name = "Aptos"
    p.font.size = Pt(size)
    p.font.bold = bold
    p.font.color.rgb = color
    if align:
        p.alignment = align
    return tb


def rule(slide, x, y, w, color=LINE, height=0.02):
    s = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(height))
    s.fill.solid(); s.fill.fore_color.rgb = color
    s.line.fill.background()
    return s


def line(slide, x1, y1, x2, y2, color=NAVY, width=1.5):
    s = slide.shapes.add_connector(1, Inches(x1), Inches(y1), Inches(x2), Inches(y2))
    s.line.color.rgb = color
    s.line.width = Pt(width)
    return s


def header(slide, title_value, kicker, number):
    slide.background.fill.solid(); slide.background.fill.fore_color.rgb = BG
    text(slide, kicker.upper(), 0.75, 0.35, 3.2, 0.25, 9, GOLD, True)
    text(slide, title_value, 0.75, 0.70, 10.6, 0.55, 27, INK, True)
    text(slide, f"{number:02d}", 12.05, 0.40, 0.45, 0.25, 11, NAVY, True)
    rule(slide, 0.75, 1.31, 11.85)


def footer(slide, value="Department Event Registration System"):
    text(slide, value, 0.75, 7.08, 7.0, 0.18, 8, MUTED)


def add_cover(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    s.background.fill.solid(); s.background.fill.fore_color.rgb = BG
    bar = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(0.18), Inches(H))
    bar.fill.solid(); bar.fill.fore_color.rgb = NAVY; bar.line.fill.background()
    rule(s, 0.78, 0.90, 1.85, GOLD, 0.06)
    text(s, "SIDDAGANGA INSTITUTE OF TECHNOLOGY  |  CSE DEPARTMENT", 0.78, 0.52, 7.2, 0.25, 10, NAVY, True)
    text(s, "Department Event\nRegistration System", 0.78, 1.45, 7.7, 1.45, 34, INK, True)
    text(s, "Software Engineering & Project Management\nS5CCS02  |  ABL Project Presentation", 0.82, 3.62, 7.3, 0.70, 16, BODY)
    text(s, "Semester 5  |  Academic Year 2026–27\nTeam of 4  |  Flask · SQLite · Docker · Jenkins · Kubernetes", 0.82, 5.45, 7.6, 0.55, 11, BODY)
    box(s, 9.38, 1.45, 2.85, 4.05, PALE, RGBColor(183, 201, 214))
    text(s, "ERS", 9.85, 2.05, 1.9, 0.7, 43, NAVY, True)
    text(s, "One place to\ndiscover events,\nregister, and manage\nattendance.", 9.85, 3.35, 1.95, 1.4, 15, BODY)
    text(s, "Prepared for internal academic presentation", 0.82, 7.02, 4.8, 0.18, 8, MUTED)


def add_standard(prs, title_value, kicker, number):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, title_value, kicker, number)
    return s


def build():
    prs = Presentation()
    prs.slide_width = Inches(W); prs.slide_height = Inches(H)
    add_cover(prs)

    s = add_standard(prs, "User requirements", "01 · Understanding the problem", 2)
    text(s, "Campus events are often announced in many places. Students miss updates, organizers track registrations manually, and attendance data becomes difficult to verify.", 0.75, 1.62, 6.9, 0.85, 16, BODY)
    text(s, "The system gives each role one clear workflow.", 0.75, 3.00, 6.0, 0.3, 14, NAVY, True)
    for x, title, body, fill in [
        (0.75, "Student", "Find events\nRegister before the deadline\nSee confirmation and status", PALE),
        (4.48, "Organizer / Faculty", "Create and edit events\nSet seats and deadlines\nView attendee list", PALE_GOLD),
        (8.22, "Admin", "Manage platform access\nMonitor event activity\nExport attendance data", PALE_TEAL),
    ]:
        box(s, x, 3.56, 3.30, 1.78, fill)
        text(s, title, x + 0.23, 3.82, 2.65, 0.28, 15, NAVY, True)
        text(s, body, x + 0.23, 4.30, 2.75, 0.78, 13, BODY)
    footer(s, "Requirement source: project brief and implemented system")

    s = add_standard(prs, "Requirement modeling", "02 · Actors and system boundary", 3)
    text(s, "Three roles interact with one shared event platform.", 0.75, 1.58, 8.6, 0.3, 15, BODY)
    box(s, 4.28, 2.62, 4.52, 1.80, PALE)
    text(s, "Department Event\nRegistration System", 5.18, 3.08, 2.75, 0.75, 21, NAVY, True, PP_ALIGN.CENTER)
    box(s, 1.15, 2.38, 2.18, 0.83, WHITE, NAVY); text(s, "Student", 1.78, 2.66, 0.95, 0.25, 15, NAVY, True, PP_ALIGN.CENTER)
    box(s, 1.15, 4.50, 2.18, 0.83, WHITE, NAVY); text(s, "Organizer / Faculty", 1.33, 4.78, 1.84, 0.25, 14, NAVY, True, PP_ALIGN.CENTER)
    box(s, 9.74, 3.27, 2.18, 0.83, WHITE, NAVY); text(s, "Admin", 10.36, 3.55, 0.95, 0.25, 15, NAVY, True, PP_ALIGN.CENTER)
    text(s, "Browse events\nRegister / unregister\nView notification", 4.50, 4.80, 1.90, 0.80, 13, BODY)
    text(s, "Create / edit / cancel\nSet capacity and deadline\nView attendees", 6.72, 4.80, 2.30, 0.80, 13, BODY)
    text(s, "User authentication\nRole-based access\nCSV export", 9.78, 4.80, 2.20, 0.80, 13, BODY)
    footer(s, "Model: actor-based use cases with a clear system boundary")

    s = add_standard(prs, "Functional requirements", "03 · What the system must do", 4)
    text(s, "Short IDs make each requirement traceable to a user story, branch, commit, test, and Jira ticket.", 0.75, 1.58, 10.8, 0.3, 15, BODY)
    left = [("FR1", "Create an account and log in"), ("FR2", "Apply Student, Organizer, and Admin roles"), ("FR3", "Create, edit, cancel, and browse events"), ("FR4", "Search and view event details")]
    right = [("FR5", "Register and unregister for an event"), ("FR6", "Prevent duplicates and enforce seat limits"), ("FR7", "Enforce the registration deadline"), ("FR8", "Notify users and export attendee CSV")]
    for items, x, fill in [(left, 0.75, PALE), (right, 6.58, PALE_GOLD)]:
        for i, (key, value) in enumerate(items):
            y = 2.30 + i * 0.84
            box(s, x, y, 5.18, 0.64, fill)
            text(s, key, x + 0.18, y + 0.18, 0.55, 0.22, 13, NAVY, True)
            text(s, value, x + 0.95, y + 0.17, 3.95, 0.25, 13, BODY)
    text(s, "Traceability key", 0.75, 6.08, 1.4, 0.25, 12, NAVY, True)
    text(s, "FR5 → ERS-5 → feature/ERS-5-registration → automated test", 2.25, 6.08, 6.7, 0.25, 12, BODY)
    footer(s, "IDs are designed for later Jira mapping")

    s = add_standard(prs, "Non-functional requirements", "04 · Quality and acceptance", 5)
    nfr = [("NFR1", "Usability", "Simple navigation and responsive pages"), ("NFR2", "Security", "Hashed passwords and role checks"), ("NFR3", "Reliability", "Validation for deadlines, capacity, and duplicates"), ("NFR4", "Performance", "Lightweight Flask + SQLite for a campus prototype"), ("NFR5", "Maintainability", "Modular routes, templates, tests, and docs"), ("NFR6", "Deployability", "Repeatable Docker and Kubernetes deployment")]
    for i, (key, name, value) in enumerate(nfr):
        y = 1.65 + i * 0.58
        text(s, key, 0.75, y, 0.70, 0.23, 11, NAVY, True)
        text(s, name, 1.65, y, 1.65, 0.23, 13, INK, True)
        text(s, value, 3.55, y, 5.95, 0.23, 13, BODY)
        rule(s, 0.75, y + 0.40, 7.75, LINE, 0.01)
    box(s, 9.40, 1.84, 2.18, 3.55, PALE_TEAL)
    text(s, "Edge cases\nchecked", 9.68, 2.15, 1.65, 0.62, 18, NAVY, True)
    text(s, "Duplicate registration\nEvent already full\nDeadline passed\nCancelled event\nUnauthorized role", 9.68, 3.10, 1.60, 1.50, 13, BODY)
    text(s, "Acceptance idea: every rule gives a clear message and leaves the database consistent.", 0.75, 6.18, 8.2, 0.3, 14, TEAL, True)
    footer(s, "Quality requirements connect the SRS to testing and deployment")

    s = add_standard(prs, "High-level design", "05 · Architecture", 6)
    text(s, "A simple three-layer web architecture keeps the prototype easy to run and easy to explain.", 0.75, 1.58, 9.4, 0.3, 15, BODY)
    for x, title, body, fill in [(0.9, "Users", "Browser\nJinja templates + JavaScript", PALE), (4.32, "Flask application", "Routes and session auth\nRole checks and validation\nEvent and registration logic", PALE_GOLD), (8.52, "SQLite", "Users · Events\nRegistrations · Notifications", PALE_TEAL)]:
        box(s, x, 2.60, 2.40 if x != 4.32 else 3.10, 1.72, fill)
        text(s, title, x + 0.26, 2.88, 2.20, 0.28, 15, NAVY, True, PP_ALIGN.CENTER)
        text(s, body, x + 0.25, 3.34, 2.20 if x != 4.32 else 2.60, 0.70, 12, BODY, False, PP_ALIGN.CENTER)
    line(s, 3.30, 3.45, 4.32, 3.45); line(s, 7.42, 3.45, 8.52, 3.45)
    text(s, "Deployment layer", 0.75, 5.00, 1.55, 0.25, 13, NAVY, True)
    for x, value in [(3.10, "Docker image"), (6.00, "Jenkins pipeline"), (8.90, "Kubernetes / Minikube")]:
        box(s, x, 4.82, 2.25, 0.82, WHITE, NAVY)
        text(s, value, x + 0.18, 5.10, 1.88, 0.25, 13, NAVY, True, PP_ALIGN.CENTER)
    line(s, 5.35, 5.23, 6.00, 5.23, GOLD); line(s, 8.25, 5.23, 8.90, 5.23, GOLD)
    footer(s, "HLD shows responsibilities, not implementation detail")

    s = add_standard(prs, "Low-level design", "06 · Modules and data", 7)
    text(s, "The implementation maps each feature to a module, team responsibility, and test.", 0.75, 1.58, 9.4, 0.3, 15, BODY)
    box(s, 0.75, 2.10, 5.42, 3.55, WHITE)
    text(s, "Application modules", 1.02, 2.38, 2.4, 0.28, 17, NAVY, True)
    mods = [("AUTH", "signup · login · roles"), ("EVENTS", "create · edit · cancel · browse"), ("REGISTRATION", "register · unregister · capacity"), ("NOTIFICATIONS", "in-app confirmation"), ("ADMIN", "attendee list · CSV export"), ("TESTS", "unit and API checks")]
    for i, (a, b) in enumerate(mods):
        y = 2.86 + i * 0.40
        text(s, a, 1.02, y, 1.35, 0.20, 10, TEAL, True); text(s, b, 2.53, y, 3.05, 0.20, 11, BODY)
    box(s, 6.78, 2.10, 5.42, 3.55, PALE)
    text(s, "Core data model", 7.05, 2.38, 2.4, 0.28, 17, NAVY, True)
    box(s, 7.18, 2.95, 1.72, 0.80, WHITE, NAVY); text(s, "User", 7.76, 3.23, 0.55, 0.20, 14, NAVY, True, PP_ALIGN.CENTER)
    box(s, 10.28, 2.95, 1.72, 0.80, WHITE, NAVY); text(s, "Event", 10.84, 3.23, 0.60, 0.20, 14, NAVY, True, PP_ALIGN.CENTER)
    box(s, 8.74, 4.38, 1.95, 0.80, WHITE, NAVY); text(s, "Registration", 8.95, 4.66, 1.55, 0.20, 14, NAVY, True, PP_ALIGN.CENTER)
    line(s, 8.90, 3.35, 10.28, 3.35); line(s, 11.14, 3.75, 9.72, 4.38); line(s, 8.05, 3.75, 9.30, 4.38)
    text(s, "User owns a role. Event has capacity and deadline. Registration links User to Event.", 7.05, 5.35, 4.55, 0.30, 12, BODY)
    footer(s, "LLD view: modules plus the entities that enforce business rules")

    s = add_standard(prs, "User workflow", "07 · Activity and sequence", 8)
    text(s, "Example: registration succeeds only after authentication, deadline, duplicate, and capacity checks.", 0.75, 1.58, 10.6, 0.3, 15, BODY)
    steps = [("1", "Login"), ("2", "Browse event"), ("3", "Select Register"), ("4", "Validate rules"), ("5", "Save registration"), ("6", "Show confirmation")]
    for i, (num, value) in enumerate(steps):
        x = 0.75 + i * 2.03
        box(s, x, 2.70, 1.68, 1.00, PALE_GOLD if i == 3 else (PALE_TEAL if i == 5 else WHITE), GOLD if i == 3 else LINE)
        text(s, num, x + 0.16, 2.93, 0.25, 0.20, 12, GOLD, True)
        text(s, value, x + 0.48, 2.92, 1.03, 0.34, 12, NAVY, True, PP_ALIGN.CENTER)
        if i < len(steps) - 1: line(s, x + 1.68, 3.20, x + 2.03, 3.20)
    for x, title, body, fill in [(1.62, "Failure paths", "Full · duplicate · late · cancelled", PALE), (5.35, "Server response", "Clear message, no bad write", PALE_GOLD), (9.08, "Success state", "Registration + notification", PALE_TEAL)]:
        box(s, x, 4.72, 2.55, 1.00, fill)
        text(s, title, x + 0.20, 4.94, 1.90, 0.22, 13, NAVY, True); text(s, body, x + 0.20, 5.32, 2.10, 0.20, 11, BODY)
    footer(s, "This flow can be explained as both an activity path and a request sequence")

    s = add_standard(prs, "Implementation and delivery", "08 · Git, CI/CD, and deployment", 9)
    text(s, "The project connects academic requirements to a repeatable delivery path.", 0.75, 1.58, 8.8, 0.3, 15, BODY)
    flow = [("Jira", "stories\nand tasks"), ("GitHub", "branch\nand PR"), ("Jenkins", "test\nand build"), ("Docker", "versioned\nimage"), ("Kubernetes", "running\nservice")]
    for i, (a, b) in enumerate(flow):
        x = 0.68 + i * 2.43
        box(s, x, 2.72, 1.90, 1.30, PALE_GOLD if i == 2 else (PALE_TEAL if i == 4 else PALE))
        text(s, a, x + 0.20, 2.98, 1.50, 0.25, 15, NAVY, True, PP_ALIGN.CENTER)
        text(s, b, x + 0.25, 3.42, 1.40, 0.42, 12, BODY, False, PP_ALIGN.CENTER)
        if i < 4: line(s, x + 1.90, 3.37, x + 2.43, 3.37, GOLD if i == 2 else NAVY)
    box(s, 1.55, 5.00, 4.55, 1.05, WHITE, NAVY); text(s, "Team workflow", 1.85, 5.25, 1.30, 0.22, 13, NAVY, True); text(s, "ERS IDs in stories, branches, commits, and PR titles", 1.85, 5.62, 3.75, 0.22, 11, BODY)
    box(s, 6.78, 5.00, 4.55, 1.05, WHITE, TEAL); text(s, "Deployment result", 7.08, 5.25, 1.60, 0.22, 13, NAVY, True); text(s, "Docker image deployed to Minikube with persistent storage", 7.08, 5.62, 3.80, 0.22, 11, BODY)
    footer(s, "ABL 1 technology flow and ABL 2 traceability flow meet here")

    s = add_standard(prs, "Testing, results, and course link", "09 · Closing summary", 10)
    box(s, 0.75, 1.67, 5.20, 3.25, PALE)
    text(s, "What we verified", 1.05, 1.98, 2.3, 0.28, 17, NAVY, True)
    text(s, "• 4 automated tests pass\n• Registration rules handle edge cases\n• Docker image builds successfully\n• Jenkins pipeline reaches deployment\n• Kubernetes service runs the application", 1.05, 2.62, 4.25, 1.65, 14, BODY)
    box(s, 6.62, 1.67, 5.65, 3.25, PALE_GOLD)
    text(s, "Why this fits SPM", 6.92, 1.98, 2.3, 0.28, 17, NAVY, True)
    text(s, "Unit 2  Requirements and UML\nUnit 3  Architecture and UI design\nUnit 4  Testing and DevOps\nUnit 5  Jira, estimation, and tracking", 6.92, 2.62, 4.55, 1.65, 14, BODY)
    text(s, "References used", 0.75, 5.45, 1.65, 0.22, 12, NAVY, True)
    text(s, "SPM Syllabus 2026–27 · project SRS/SDS · UML, Agile/Scrum, testing, DevOps, and Jira topics from the prescribed syllabus", 0.75, 5.82, 10.8, 0.38, 11, BODY)
    text(s, "Thank you", 0.75, 6.65, 1.5, 0.28, 17, TEAL, True)
    footer(s, "Questions: requirements, design, testing, or deployment")

    prs.save(OUT)
    print(OUT)


if __name__ == "__main__":
    build()
