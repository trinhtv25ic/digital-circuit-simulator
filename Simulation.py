import tkinter as tk
import random
import csv
from tkinter import ttk
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
# =========================
# =========================
root = tk.Tk()
root.title("Interactive Digital Circuit Simulator")
root.geometry("1300x760")
root.configure(bg="#1e1e1e")
canvas = tk.Canvas(root, width=1300, height=700, bg="#1e1e1e", highlightthickness=0)
canvas.pack()
# Khung chứa mạch điện
canvas.create_rectangle(20, 12, 850, 400, outline="#FFFFFF", width=3)
# Biến điều khiển hệ thống
input_a = 0
input_b = 0
input_cin = 0  # Biến mới cho Full Adder
running = False
results = []
count_total = 0
count_sum = 0
count_carry = 0
# Biến quản lý mạch đang chọn
circuit_var = tk.StringVar(value="Half Adder")
# =========================
# =========================
canvas.create_text(450, 30, text="DIGITAL CIRCUIT SIMULATOR", fill="#00ffcc", font=("Arial", 22, "bold"))
# Đường dây đầu vào
line_a1 = canvas.create_line(80, 150, 250, 150, width=5, fill="#ff4444")
line_a2 = canvas.create_line(250, 150, 250, 110, width=5, fill="#ff4444")
line_a3 = canvas.create_line(250, 150, 250, 260, width=5, fill="#ff4444")
line_b1 = canvas.create_line(80, 300, 250, 300, width=5, fill="#ff4444")
line_b2 = canvas.create_line(250, 300, 250, 190, width=5, fill="#ff4444")
line_b3 = canvas.create_line(250, 300, 250, 340, width=5, fill="#ff4444")
text_a = canvas.create_text(50, 150, text="A", fill="white", font=("Arial", 18, "bold"))
text_b = canvas.create_text(50, 300, text="B", fill="white", font=("Arial", 18, "bold"))
# Cổng Logic thứ 1 (Trên)
canvas.create_oval(250, 70, 420, 230, outline="white", width=3)
label_gate1 = canvas.create_text(335, 150, text="XOR", fill="white", font=("Arial", 18, "bold"))
# Cổng Logic thứ 2 (Dưới)
canvas.create_rectangle(250, 240, 420, 360, outline="white", width=3)
label_gate2 = canvas.create_text(335, 300, text="AND", fill="white", font=("Arial", 18, "bold"))
# Đường dây và Nhãn đầu ra
line_sum = canvas.create_line(420, 150, 700, 150, width=5, fill="#ff4444")
line_carry = canvas.create_line(420, 300, 700, 300, width=5, fill="#ff4444")
label_out1 = canvas.create_text(760, 150, text="SUM", fill="white", font=("Arial", 16, "bold"))
label_out2 = canvas.create_text(770, 300, text="CARRY", fill="white", font=("Arial", 16, "bold"))
# Văn bản thống kê trạng thái
status_text = canvas.create_text(630, 530, text="", fill="#00ffcc", font=("Consolas", 14, "bold"), justify="center")

# =========================
# =========================
table = ttk.Treeview(root, columns=("Run", "A", "B", "Cin", "OUT1", "OUT2"), show="headings", height=8)
table.heading("Run", text="Run")
table.heading("A", text="A")
table.heading("B", text="B")
table.heading("Cin", text="Cin")
table.heading("OUT1", text="Output 1")
table.heading("OUT2", text="Output 2")

table.column("Run", width=60)
table.column("A", width=50)
table.column("B", width=50)
table.column("Cin", width=50)
table.column("OUT1", width=95)
table.column("OUT2", width=95)
table.place(x=880, y=80)
table_label = tk.Label(root, text="📋 SIMULATION DATA LOG", bg="#1e1e1e", fg="#00ffcc", font=("Arial", 14, "bold"))
table_label.place(x=880, y=45)
fig = Figure(figsize=(4, 3), dpi=100)
ax = fig.add_subplot(111)
chart = FigureCanvasTkAgg(fig, root)
chart.get_tk_widget().place(x=880, y=330)

# =========================
# =========================
def get_circuit_logic(a, b, cin):
    """Hàm xử lý core logic tích hợp thêm Full Adder"""
    circuit = circuit_var.get()
    
    if circuit == "Half Adder":
        out1 = a ^ b  # SUM
        out2 = a & b  # CARRY
    elif circuit == "Half Subtractor":
        out1 = a ^ b        # DIFFERENCE
        out2 = (1 - a) & b  # BORROW
    elif circuit == "AND & OR Gates":
        out1 = a & b  # AND
        out2 = a | b  # OR
    elif circuit == "Full Adder":
        out1 = a ^ b ^ cin  # SUM
        out2 = (a & b) | (cin & (a ^ b))  # CARRY OUT
    else:
        out1, out2 = 0, 0
    return out1, out2

def change_circuit_ui(*args):
    """Cập nhật giao diện động dựa trên mạch được chọn"""
    circuit = circuit_var.get()
    global input_cin
    # Reset nút bấm Cin dựa trên loại mạch
    if circuit == "Full Adder":
        cin_btn.config(state="normal", text=f"Cin: {input_cin}")
    else:
        cin_btn.config(state="disabled", text="Cin: N/A")
        input_cin = 0  # Các mạch khác không cần số nhớ đầu vào
        
    if circuit == "Half Adder":
        canvas.itemconfig(label_gate1, text="XOR")
        canvas.itemconfig(label_gate2, text="AND")
        canvas.itemconfig(label_out1, text="SUM")
        canvas.itemconfig(label_out2, text="CARRY")
        table.heading("OUT1", text="SUM")
        table.heading("OUT2", text="CARRY")
    elif circuit == "Half Subtractor":
        canvas.itemconfig(label_gate1, text="XOR")
        canvas.itemconfig(label_gate2, text="N-AND")
        canvas.itemconfig(label_out1, text="DIFF")
        canvas.itemconfig(label_out2, text="BORROW")
        table.heading("OUT1", text="DIFF")
        table.heading("OUT2", text="BORROW")
    elif circuit == "AND & OR Gates":
        canvas.itemconfig(label_gate1, text="AND")
        canvas.itemconfig(label_gate2, text="OR")
        canvas.itemconfig(label_out1, text="OUT_AND")
        canvas.itemconfig(label_out2, text="OUT_OR")
        table.heading("OUT1", text="OUT_AND")
        table.heading("OUT2", text="OUT_OR")
    elif circuit == "Full Adder":
        canvas.itemconfig(label_gate1, text="XORx2")
        canvas.itemconfig(label_gate2, text="AOI")
        canvas.itemconfig(label_out1, text="SUM")
        canvas.itemconfig(label_out2, text="C_OUT")
        table.heading("OUT1", text="SUM")
        table.heading("OUT2", text="C_OUT")
        
    reset_stats()
    update_circuit()

# =========================
# =========================
def update_circuit():
    global input_a, input_b, input_cin, count_total, count_sum, count_carry
    active = "#00ffcc"
    inactive = "#ff4444"
    
    color_a = active if input_a else inactive
    color_b = active if input_b else inactive
    
    for line in [line_a1, line_a2, line_a3]:
        canvas.itemconfig(line, fill=color_a)
    for line in [line_b1, line_b2, line_b3]:
        canvas.itemconfig(line, fill=color_b)
        
    sum_out, carry_out = get_circuit_logic(input_a, input_b, input_cin)
    
    canvas.itemconfig(line_sum, fill=active if sum_out else inactive)
    canvas.itemconfig(line_carry, fill=active if carry_out else inactive)
    
    lbl1 = canvas.itemcget(label_out1, "text")
    lbl2 = canvas.itemcget(label_out2, "text")
    
    cin_str = f"  Cin={input_cin}  " if circuit_var.get() == "Full Adder" else "  "
    
    canvas.itemconfig(status_text, text=(
        f"A={input_a}    B={input_b}{cin_str}{lbl1}={sum_out}    {lbl2}={carry_out}\n"
        f"{lbl1} ON: {count_sum}/{count_total}    |    {lbl2} ON: {count_carry}/{count_total}"
    ))

def toggle_a(event):
    global input_a
    input_a = 1 - input_a
    update_circuit()

def toggle_b(event):
    global input_b
    input_b = 1 - input_b
    update_circuit()

def toggle_cin():
    global input_cin
    if circuit_var.get() == "Full Adder":
        input_cin = 1 - input_cin
        cin_btn.config(text=f"Cin: {input_cin}")
        update_circuit()

for item in [line_a1, text_a]:
    canvas.tag_bind(item, "<Button-1>", toggle_a)
for item in [line_b1, text_b]:
    canvas.tag_bind(item, "<Button-1>", toggle_b)

def auto_run():
    global running
    running = not running
    auto_btn.config(text="STOP" if running else "▶ Auto Run")
    run_loop()

def run_loop():
    global input_a, input_b, input_cin, running, results, count_total, count_sum, count_carry

    if running:
        input_a = random.randint(0, 1)
        input_b = random.randint(0, 1)
        if circuit_var.get() == "Full Adder":
            input_cin = random.randint(0, 1)
            cin_btn.config(text=f"Cin: {input_cin}")
        else:
            input_cin = 0

        sum_out, carry_out = get_circuit_logic(input_a, input_b, input_cin)
        count_total += 1

        if sum_out == 1: count_sum += 1
        if carry_out == 1: count_carry += 1

        update_circuit()
        update_graph()

        results.append([count_total, input_a, input_b, input_cin, sum_out, carry_out])
        table.insert("", "end", values=(count_total, input_a, input_b, input_cin, sum_out, carry_out))

        root.after(500, run_loop)

def reset_stats():
    global count_total, count_sum, count_carry, results
    count_total = 0
    count_sum = 0
    count_carry = 0
    results = []
    for row in table.get_children():
        table.delete(row)
    update_graph()
    canvas.itemconfig(status_text, text="Statistics Reset")

def run_simulation():
    global results, count_total, count_sum, count_carry
    results = []
    for row in table.get_children():
        table.delete(row)
    count_total = 0
    count_sum = 0
    count_carry = 0
    n = int(se.get())
    for i in range(n):
        a = random.randint(0, 1)
        b = random.randint(0, 1)
        cin = random.randint(0, 1) if circuit_var.get() == "Full Adder" else 0
        
        sum_out, carry_out = get_circuit_logic(a, b, cin)
        
        results.append([i+1, a, b, cin, sum_out, carry_out])
        table.insert("", "end", values=(i+1, a, b, cin, sum_out, carry_out))
        count_total += 1
        if sum_out == 1: count_sum += 1
        if carry_out == 1: count_carry += 1
        
    p_sum = (count_sum / count_total) * 100
    p_carry = (count_carry / count_total) * 100
    
    lbl1 = canvas.itemcget(label_out1, "text")
    lbl2 = canvas.itemcget(label_out2, "text")
    
    canvas.itemconfig(status_text, text=(
        f"Total Simulations: {count_total}\n"
        f"{lbl1}=1 : {p_sum:.1f}%    {lbl2}=1 : {p_carry:.1f}%"
    ))
    root.after(100, update_graph)

def export_csv():
    global results
    with open("simulation_results.csv", mode="w", newline="") as file:
        writer = csv.writer(file)
        lbl1 = canvas.itemcget(label_out1, "text")
        lbl2 = canvas.itemcget(label_out2, "text")
        writer.writerow(["Run", "A", "B", "Cin", lbl1, lbl2])
        writer.writerows(results)
    canvas.itemconfig(status_text, text="CSV Exported Successfully!")

def update_graph():
    ax.clear()
    lbl1 = canvas.itemcget(label_out1, "text")
    lbl2 = canvas.itemcget(label_out2, "text")
    
    labels = [f"{lbl1}=1", f"{lbl2}=1"]
    values = [count_sum, count_carry]

    ax.bar(labels, values, color=['#00ffcc', '#ff4444'])
    ax.set_ylim(0, max(count_total, 1))
    ax.set_title("Simulation Statistics")
    chart.draw_idle()

# =========================
# =========================
control_frame = tk.Frame(root, bg="#2b2b2b", highlightbackground="#99FFFF", highlightthickness=2)
control_frame.place(x=20, y=430, width=400, height=320)

title_control = tk.Label(control_frame, text="Control Panel", bg="#2b2b2b", fg="white", font=("Arial", 16, "bold"))
title_control.pack(pady=5)

circuit_menu = ttk.Combobox(control_frame, textvariable=circuit_var, state="readonly", font=("Arial", 12))
circuit_menu['values'] = ("Half Adder", "Half Subtractor", "AND & OR Gates", "Full Adder")
circuit_menu.pack(pady=5)
circuit_menu.bind("<<ComboboxSelected>>", change_circuit_ui)

top_frame = tk.Frame(control_frame, bg="#2b2b2b")
top_frame.pack(fill="x", padx=10)

auto_btn = tk.Button(top_frame, text="▶ Auto Run", command=auto_run, bg="#3a3a3a", fg="white", font=("Arial", 14, "bold"), width=14, height=2)
auto_btn.pack(side="left", padx=5)

right_frame = tk.Frame(top_frame, bg="#2b2b2b")
right_frame.pack(side="left", fill="y")

reset_btn = tk.Button(right_frame, text="↺ Reset", command=reset_stats, bg="#3a3a3a", fg="white", font=("Arial", 12, "bold"), width=12)
reset_btn.pack(pady=2)

export_btn = tk.Button(right_frame, text="💾 Export", command=export_csv, bg="#3a3a3a", fg="white", font=("Arial", 12, "bold"), width=12)
export_btn.pack(pady=2)

# Nút bấm trung gian để điều chỉnh giá trị Cin bằng tay
cin_btn = tk.Button(right_frame, text="Cin: N/A", command=toggle_cin, bg="#3a3a3a", fg="white", font=("Arial", 12, "bold"), width=12, state="disabled")
cin_btn.pack(pady=2)

bottom_frame = tk.Frame(control_frame, bg="#2b2b2b")
bottom_frame.pack(pady=5)

sl = tk.Label(bottom_frame, text="Simulation count:", bg="#2b2b2b", fg="white", font=("Arial", 14, "bold"))
sl.pack(side="left", padx=10)

se = tk.Entry(bottom_frame, width=10, font=("Arial", 14))
se.pack(side="left")
se.insert(0, "100")

run_btn = tk.Button(control_frame, text="⚡ Run Batch", command=run_simulation, bg="#3a3a3a", fg="white", font=("Arial", 14, "bold"), width=20, height=1)
run_btn.pack(pady=5)

# Khởi chạy cập nhật trạng thái ban đầu
update_circuit()
root.mainloop()