from fpdf import FPDF

class PDF(FPDF):
    def header(self):
        self.set_font("Arial", "B", 14)
        self.cell(0, 10, "Unit 4: Pipelining & Multiprocessors – 10 Marks Questions", ln=True, align="C")
        self.ln(5)

    def chapter_title(self, title):
        self.set_font("Arial", "B", 12)
        self.multi_cell(0, 8, title)
        self.ln(1)

    def chapter_body(self, text):
        self.set_font("Arial", "", 11)
        self.multi_cell(0, 6, text)
        self.ln()

pdf = PDF()
pdf.add_page()

qa_pairs = {
    "Q1. Explain pipelining. Discuss throughput and speedup with formulas and diagrams.":
    """Pipelining is a technique used in advanced CPUs to execute multiple instructions simultaneously by dividing the execution process into different stages.

**Stages of a pipeline**: 
1. Instruction Fetch (IF)
2. Instruction Decode (ID)
3. Execute (EX)
4. Memory Access (MEM)
5. Write Back (WB)

Each stage completes a part of the instruction, and while one instruction is in one stage, others can occupy different stages.

**Throughput**: Number of instructions completed per unit time.

**Speedup Formula**:
    Speedup = (Time for n instructions in non-pipelined) / (Time for n instructions in pipelined)

    Ideal Speedup = n / (k + (n - 1)) ≈ n / k
    Where:
    - n = number of instructions
    - k = number of stages

**Diagram**: https://www.geeksforgeeks.org/wp-content/uploads/Instruction-Pipeline.png

**Advantages**:
- Increases instruction throughput
- Efficient utilization of processor stages
- Reduces execution time per instruction (on average)""",

    "Q2. What are pipeline hazards? Explain the types and how to handle each.":
    """Pipeline hazards are situations that prevent the next instruction in the instruction stream from executing during its designated clock cycle.

**Types of Hazards**:
1. **Structural Hazards**:
   - Caused by hardware resource conflicts.
   - Example: Only one memory unit shared by both instruction and data.
   - **Solution**: Duplicate hardware or reordering.

2. **Data Hazards**:
   - Caused by data dependencies between instructions.
   - Types: RAW (Read After Write), WAR, WAW.
   - **Solution**: Forwarding, stalling, compiler-level optimization.

3. **Control Hazards**:
   - Caused by branch or jump instructions.
   - **Solution**: Branch prediction, delayed branching, flushing.

**Diagram**: https://media.geeksforgeeks.org/wp-content/uploads/20230713181022/PipelineHazards.png""",

    "Q3. Explain the stages of instruction pipeline with a block diagram and an example.":
    """**Instruction Pipeline Stages**:

1. **Fetch (IF)** – Instruction is fetched from memory.
2. **Decode (ID)** – Instruction is decoded to understand the operation.
3. **Execute (EX)** – Operation is performed on ALU.
4. **Memory Access (MEM)** – Memory is accessed (for load/store).
5. **Write Back (WB)** – Result is written back to register.

**Example**:
- Suppose we execute 5 instructions in a 5-stage pipeline. Each instruction enters a new stage per cycle.

| Cycle | I1 | I2 | I3 | I4 | I5 |
|-------|----|----|----|----|----|
| 1     | IF |    |    |    |    |
| 2     | ID | IF |    |    |    |
| 3     | EX | ID | IF |    |    |
| 4     | MEM| EX | ID | IF |    |
| 5     | WB | MEM| EX | ID | IF |

**Diagram**: https://cdn.javatpoint.com/computer-architecture/images/instruction-pipeline.png""",

    "Q4. Describe Flynn’s classification of computer architectures with diagrams (SISD, SIMD, MISD, MIMD).":
    """Flynn’s taxonomy classifies computers based on the number of instruction and data streams:

1. **SISD (Single Instruction, Single Data)**:
   - Classic uniprocessor system.
   - One instruction operates on one data at a time.
   - Example: Intel 8086.

2. **SIMD (Single Instruction, Multiple Data)**:
   - Single instruction is applied to multiple data items.
   - Used in array processors or GPUs.
   - Example: Intel AVX.

3. **MISD (Multiple Instruction, Single Data)**:
   - Multiple instructions operate on a single data stream.
   - Rare in practice.

4. **MIMD (Multiple Instruction, Multiple Data)**:
   - Multiple processors execute different instructions on different data.
   - Used in modern multiprocessor systems.

**Diagram**: https://static.javatpoint.com/computer/images/flynn-s-taxonomy.png"""
}

# Add questions and answers to PDF
for question, answer in qa_pairs.items():
    pdf.chapter_title(question)
    pdf.chapter_body(answer)

# Save the PDF
pdf_path = "/mnt/data/Unit_4_10_Marks_Answers.pdf"
pdf.output(pdf_path)

pdf_path
