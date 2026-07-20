import threading
import tkinter as tk
from tkinter import ttk

from agent import preguntar

def build_interface() -> None:
    root = tk.Tk()
    root.title("AI Document Agent")
    root.geometry("800x600")
    root.minsize(640, 480)

    root.columnconfigure(0, weight=1)
    root.rowconfigure(0, weight=1)

    main_frame = ttk.Frame(root, padding=12)
    main_frame.grid(row=0, column=0, sticky="nsew")
    main_frame.columnconfigure(0, weight=1)
    main_frame.rowconfigure(1, weight=1)

    title_label = ttk.Label(main_frame, text="AI Document Agent", font=("Segoe UI", 18, "bold"))
    title_label.grid(row=0, column=0, sticky="w", pady=(0, 8))

    chat_frame = ttk.Frame(main_frame)
    chat_frame.grid(row=1, column=0, sticky="nsew")
    chat_frame.columnconfigure(0, weight=1)
    chat_frame.rowconfigure(0, weight=1)

    chat_text = tk.Text(chat_frame, wrap="word", state="disabled", height=20)
    chat_scrollbar = ttk.Scrollbar(chat_frame, orient="vertical", command=chat_text.yview)
    chat_text.configure(yscrollcommand=chat_scrollbar.set)

    chat_text.grid(row=0, column=0, sticky="nsew")
    chat_scrollbar.grid(row=0, column=1, sticky="ns")

    input_frame = ttk.Frame(main_frame)
    input_frame.grid(row=2, column=0, sticky="ew", pady=(12, 0))
    input_frame.columnconfigure(0, weight=1)

    question_var = tk.StringVar()
    question_entry = ttk.Entry(input_frame, textvariable=question_var)
    question_entry.grid(row=0, column=0, sticky="ew")
    question_entry.focus()

    send_button = ttk.Button(input_frame, text="Enviar")
    send_button.grid(row=0, column=1, padx=(8, 0))

    status_var = tk.StringVar(value="Listo para responder.")
    status_label = ttk.Label(main_frame, textvariable=status_var)
    status_label.grid(row=3, column=0, sticky="w", pady=(8, 0))

    def append_message(author: str, message: str) -> None:
        chat_text.configure(state="normal")
        chat_text.insert("end", f"{author}: {message}\n\n")
        chat_text.see("end")
        chat_text.configure(state="disabled")

    def set_busy(is_busy: bool) -> None:
        state = "disabled" if is_busy else "normal"
        question_entry.configure(state=state)
        send_button.configure(state=state)

    def handle_response(question: str) -> None:
        try:
            response = preguntar(question)
        except Exception:
            response = "Hubo un error al procesar tu pregunta. Por favor, intenta de nuevo."

        def update_ui() -> None:
            append_message("🤖 LLM", response)
            status_var.set("Listo para responder.")
            set_busy(False)
            question_var.set("")
            question_entry.focus()

        root.after(0, update_ui)

    def send_question() -> None:
        question = question_var.get().strip()
        if not question:
            status_var.set("Escribe una pregunta antes de enviar.")
            return

        append_message("👤 Tú", question)
        status_var.set("Consultando los documentos...")
        set_busy(True)
        threading.Thread(target=handle_response, args=(question,), daemon=True).start()

    def on_enter(event: tk.Event) -> str:
        send_question()
        return "break"

    send_button.configure(command=send_question)
    question_entry.bind("<Return>", on_enter)

    append_message("Sistema", "Chat interface ready. Ask your question below.")

    root.mainloop()


if __name__ == "__main__":
    build_interface()