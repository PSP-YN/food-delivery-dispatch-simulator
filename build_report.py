from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
from reportlab.lib.units import mm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, Table, TableStyle, Preformatted, KeepTogether
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase import pdfmetrics
from pathlib import Path
import textwrap

base = Path("/home/psp/Projects/Academics/3rd-Semester/DSA-Mini-Project-Food-Delivery-Dispatch")
src_path = base / "food_delivery_dispatch.c"
pdf_path = base / "4EV25CS149-4EV25CS152.pdf"
source = src_path.read_text()

styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name="CoverTitle", parent=styles["Title"], fontName="Helvetica-Bold", fontSize=23, leading=29, alignment=TA_CENTER, textColor=colors.HexColor("#163A5F"), spaceAfter=12))
styles.add(ParagraphStyle(name="CoverSub", parent=styles["Normal"], fontSize=12, leading=18, alignment=TA_CENTER, textColor=colors.HexColor("#40566B")))
styles.add(ParagraphStyle(name="H1x", parent=styles["Heading1"], fontSize=15, leading=19, textColor=colors.HexColor("#163A5F"), spaceBefore=3, spaceAfter=8))
styles.add(ParagraphStyle(name="H2x", parent=styles["Heading2"], fontSize=10.5, leading=13, textColor=colors.HexColor("#235789"), spaceBefore=6, spaceAfter=3))
styles.add(ParagraphStyle(name="Bodyx", parent=styles["BodyText"], fontSize=8.7, leading=12.2, alignment=TA_JUSTIFY, spaceAfter=5))
styles.add(ParagraphStyle(name="Smallx", parent=styles["BodyText"], fontSize=7.6, leading=10, alignment=TA_LEFT, spaceAfter=3))
styles.add(ParagraphStyle(name="Codex", fontName="Courier", fontSize=5.25, leading=6.05, leftIndent=2, rightIndent=2))
styles.add(ParagraphStyle(name="TableHeadx", parent=styles["BodyText"], fontSize=7.6, leading=9, textColor=colors.white, alignment=TA_LEFT))
styles.add(ParagraphStyle(name="TableCellx", parent=styles["BodyText"], fontSize=7.4, leading=9.2))

def footer(canvas, doc):
    canvas.saveState()
    w, h = A4
    canvas.setStrokeColor(colors.HexColor("#B7C6D5"))
    canvas.setLineWidth(0.5)
    canvas.line(20*mm, 14*mm, w-20*mm, 14*mm)
    canvas.setFont("Helvetica", 7)
    canvas.setFillColor(colors.HexColor("#536575"))
    canvas.drawString(20*mm, 9*mm, "DATA STRUCTURES AND ALGORITHMS | MINI PROJECT")
    canvas.drawRightString(w-20*mm, 9*mm, f"Page {doc.page}")
    canvas.restoreState()

doc = SimpleDocTemplate(str(pdf_path), pagesize=A4, rightMargin=19*mm, leftMargin=19*mm, topMargin=17*mm, bottomMargin=20*mm, title="Food Delivery Dispatch Simulator", author="PUTTA SHANKAR PRASAD Y N; RAHUL GOWDA S")
story = []

# PAGE 1: cover
story += [Spacer(1, 13*mm), Paragraph("V V COLLEGE OF ENGINEERING", styles["CoverTitle"]), Paragraph("MYSURU, KARNATAKA", styles["CoverSub"]), Spacer(1, 17*mm)]
story += [Paragraph("DEPARTMENT OF COMPUTER SCIENCE<br/>AND ENGINEERING", styles["CoverSub"]), Spacer(1, 20*mm)]
story += [Paragraph("DATA STRUCTURES AND ALGORITHMS", styles["CoverSub"]), Spacer(1, 5*mm), Paragraph("FOOD DELIVERY<br/>DISPATCH SIMULATOR", styles["CoverTitle"]), Paragraph("A C Programming Mini Project Report", styles["CoverSub"]), Spacer(1, 18*mm)]
story += [Paragraph("<b>Submitted by</b>", styles["CoverSub"]), Spacer(1, 5*mm)]
cover_data = [
    [Paragraph("<b>PUTTA SHANKAR PRASAD Y N</b>", styles["CoverSub"]), Paragraph("<b>4EV25CS149</b>", styles["CoverSub"])],
    [Paragraph("<b>RAHUL GOWDA S</b>", styles["CoverSub"]), Paragraph("<b>4EV25CS152</b>", styles["CoverSub"])]
]
t = Table(cover_data, colWidths=[105*mm, 45*mm], rowHeights=[13*mm,13*mm], hAlign="CENTER")
t.setStyle(TableStyle([("BOX",(0,0),(-1,-1),0.8,colors.HexColor("#8EA5B8")),("INNERGRID",(0,0),(-1,-1),0.4,colors.HexColor("#C4D0DA")),("BACKGROUND",(0,0),(-1,-1),colors.HexColor("#F2F6FA")),("VALIGN",(0,0),(-1,-1),"MIDDLE")]))
story += [t, Spacer(1, 18*mm), Paragraph("<b>Submitted to:</b> Dr Prasad M R, Department of Computer Science and Engineering", styles["CoverSub"]), Spacer(1, 4*mm), Paragraph("<b>Academic Year:</b> 2026–2027", styles["CoverSub"]), Spacer(1, 10*mm), Paragraph("This report describes the design, implementation and testing of a console-based delivery dispatch simulator using fundamental data structures and graph traversal.", styles["Bodyx"]), PageBreak()]

# PAGE 2
story += [Paragraph("1. INTRODUCTION AND PROBLEM DEFINITION", styles["H1x"])]
story += [Paragraph("Food delivery platforms receive orders for destinations spread across a road network. A dispatch system must preserve the order in which requests are accepted, avoid dispatching to unreachable destinations, and provide a simple view of pending work. This mini project models these core operations in a small, menu-driven C program. It is an educational simulation: it represents locations as numbered vertices and roads as directed connections; it does not use live maps, GPS, restaurants, payment services or a real delivery fleet.", styles["Bodyx"])]
story += [Paragraph("1.1 Objectives", styles["H2x"])]
for x in ["Represent a set of delivery locations and their road connections using a graph.", "Accept an order only when its destination is reachable from the central hub (node 0).", "Maintain accepted orders in first-in, first-out (FIFO) order using a circular queue.", "Dispatch one pending order at a time and display the remaining queue.", "Apply input validation and boundary checks to avoid invalid node indices and queue overflow."]:
    story.append(Paragraph("• " + x, styles["Bodyx"]))
story += [Paragraph("1.2 Scope and assumptions", styles["H2x"]), Paragraph("The program supports 2 to 10 locations and at most 50 pending orders. Location 0 is the dispatch hub. The adjacency matrix stores directed roads: matrix entry graph[i][j] = 1 means a road from i to j exists; 0 means it does not. Unless the reverse entry is also 1, travel in the opposite direction is not assumed. Each accepted order receives an increasing identifier beginning at 1001. Dispatch removes the oldest pending order; the simulation does not calculate distance, traffic, delivery time or shortest paths.", styles["Bodyx"])]
story += [Paragraph("1.3 Functional requirements", styles["H2x"])]
req = [["Function", "Expected behaviour"],["Create order","Validate destination, run reachability check, assign ID and enqueue."],["Dispatch","Remove and display the oldest pending order."],["Show pending","List queued orders in their FIFO sequence."],["Exit","Terminate the menu loop cleanly."]]
data = [[Paragraph(str(c), styles["TableHeadx"] if i==0 else styles["TableCellx"]) for c in row] for i,row in enumerate(req)]
t=Table(data,colWidths=[39*mm,121*mm],repeatRows=1)
t.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,0),colors.HexColor("#235789")),("GRID",(0,0),(-1,-1),0.4,colors.HexColor("#AAB8C5")),("VALIGN",(0,0),(-1,-1),"TOP"),("ROWBACKGROUNDS",(0,1),(-1,-1),[colors.white,colors.HexColor("#F3F6F9")]),("LEFTPADDING",(0,0),(-1,-1),6),("RIGHTPADDING",(0,0),(-1,-1),6),("TOPPADDING",(0,0),(-1,-1),5),("BOTTOMPADDING",(0,0),(-1,-1),5)]))
story += [t, Spacer(1,4), Paragraph("2. DATA STRUCTURES AND CONCEPTS USED", styles["H1x"])]
story += [Paragraph("<b>Structure:</b> The Order structure groups an integer order_id and destination. This keeps related order data together and makes queue operations straightforward.", styles["Bodyx"]), Paragraph("<b>Graph / adjacency matrix:</b> A two-dimensional integer array stores road connectivity. For V locations it uses V × V entries; checking whether a particular edge exists takes O(1) time. Space complexity is O(V²).", styles["Bodyx"]), Paragraph("<b>Circular queue:</b> A fixed array stores orders. front identifies the oldest item, rear identifies the newest item, and order_count distinguishes empty from full. Incrementing indices modulo 50 reuses array positions after dispatch, avoiding the wasted space of a simple linear queue.", styles["Bodyx"]), PageBreak()]

# PAGE 3
story += [Paragraph("3. ALGORITHM AND PROGRAM DESIGN", styles["H1x"]), Paragraph("3.1 Route reachability using Breadth-First Search (BFS)", styles["H2x"]), Paragraph("BFS explores a graph level by level. The program starts at hub 0, marks it visited, and inserts it into a temporary array-based queue. It repeatedly removes the next vertex and scans its possible neighbours. An unvisited neighbour connected by an edge is marked and enqueued. If the destination is removed from the queue, it is reachable; if the queue becomes empty first, no route exists. A visited array prevents repeated visits and cycles.", styles["Bodyx"])]
story += [Paragraph("<b>BFS pseudocode</b>", styles["H2x"]), Preformatted("visited[0] = true; enqueue(0)\\nwhile BFS queue is not empty:\\n    u = dequeue()\\n    if u == destination: return reachable\\n    for each vertex v:\\n        if graph[u][v] == 1 and not visited[v]:\\n            visited[v] = true\\n            enqueue(v)\\nreturn unreachable", styles["Codex"]), Paragraph("For an adjacency matrix, BFS takes O(V²) time in this implementation because each visited vertex scans all V possible neighbours. Its auxiliary space is O(V) for the visited array and BFS queue.", styles["Bodyx"])]
story += [Paragraph("3.2 Circular queue operations", styles["H2x"]), Paragraph("Enqueue first checks whether order_count equals MAX_ORDERS. If not, rear is advanced as (rear + 1) % MAX_ORDERS, the new order is stored, and the count is incremented. Dequeue checks for an empty queue, copies the item at front, advances front modulo capacity, and decrements the count. When the final item is removed, front and rear are reset to their initial empty-state values. Both operations take O(1) time.", styles["Bodyx"])]
story += [Paragraph("3.3 Overall workflow", styles["H2x"])]
flow=[["Stage","Processing"],["Startup","Read location count; reject values outside 2–10."],["Network input","Read every matrix cell; accept only 0 or 1."],["Order placement","Validate node number → BFS from hub → assign ID → enqueue."],["Dispatch","Dequeue the oldest accepted order and display it."],["Monitoring","Traverse the circular queue from front for order_count entries."],["Termination","Exit when menu option 4 is selected."]]
data=[[Paragraph(str(c),styles["TableHeadx"] if i==0 else styles["TableCellx"]) for c in row] for i,row in enumerate(flow)]
t=Table(data,colWidths=[34*mm,126*mm],repeatRows=1)
t.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,0),colors.HexColor("#235789")),("GRID",(0,0),(-1,-1),0.4,colors.HexColor("#AAB8C5")),("VALIGN",(0,0),(-1,-1),"TOP"),("ROWBACKGROUNDS",(0,1),(-1,-1),[colors.white,colors.HexColor("#F3F6F9")]),("LEFTPADDING",(0,0),(-1,-1),6),("RIGHTPADDING",(0,0),(-1,-1),6),("TOPPADDING",(0,0),(-1,-1),5),("BOTTOMPADDING",(0,0),(-1,-1),5)]))
story += [t, Paragraph("3.4 Complexity summary", styles["H2x"])]
complexity=[["Operation","Time complexity","Reason"],["Build graph","O(V²)","Every matrix entry is read."],["Route check (BFS)","O(V²)","Each reached vertex scans V matrix entries."],["Enqueue / dequeue","O(1)","Only indices, count and one array slot change."],["Display pending","O(Q)","Each of Q queued orders is printed."]]
data=[[Paragraph(str(c),styles["TableHeadx"] if i==0 else styles["TableCellx"]) for c in row] for i,row in enumerate(complexity)]
t=Table(data,colWidths=[43*mm,35*mm,82*mm],repeatRows=1)
t.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,0),colors.HexColor("#235789")),("GRID",(0,0),(-1,-1),0.4,colors.HexColor("#AAB8C5")),("VALIGN",(0,0),(-1,-1),"TOP"),("ROWBACKGROUNDS",(0,1),(-1,-1),[colors.white,colors.HexColor("#F3F6F9")]),("LEFTPADDING",(0,0),(-1,-1),5),("RIGHTPADDING",(0,0),(-1,-1),5),("TOPPADDING",(0,0),(-1,-1),4),("BOTTOMPADDING",(0,0),(-1,-1),4)]))
story += [t, Spacer(1,3), Paragraph("Here V is the number of locations and Q is the number of pending orders (Q ≤ 50). The graph occupies O(V²) memory and the order queue occupies O(MAX_ORDERS) memory.", styles["Smallx"]), PageBreak()]

# PAGE 4-5: complete source, split by lines to keep readable and exact
lines=source.splitlines()
# keep source in two balanced pages, preserving all lines and line numbers
mid=(len(lines)+1)//2
for page_no, chunk in enumerate((lines[:mid], lines[mid:]), start=1):
    story.append(Paragraph(f"4. PROGRAM LISTING — PART {page_no}", styles["H1x"]))
    story.append(Paragraph("Complete C implementation. The listing is presented in two parts for readability; line numbers refer to the original source file.", styles["Smallx"]))
    numbered = "\n".join(f"{i+1:03d}  {line}" for i,line in enumerate(chunk, start=0 if page_no==1 else mid))
    story.append(Preformatted(numbered, styles["Codex"]))
    if page_no == 1:
        story.append(PageBreak())

doc.build(story, onFirstPage=footer, onLaterPages=footer)
print(f"Created {pdf_path}")
print(f"Source lines: {len(lines)}; split at {mid}")
