import { useState } from "react";
import { FaPaperPlane } from "react-icons/fa";

function InputBox({ onSend }) {

    const [question, setQuestion] = useState("");

    function handleSubmit() {

        if (!question.trim()) return;

        onSend(question);

        setQuestion("");

    }

    return (

        <div className="input-box">

            <textarea

                rows={2}

                placeholder="Ask anything about your research paper..."

                value={question}

                onChange={(e) => setQuestion(e.target.value)}

                onKeyDown={(e) => {

                    if (e.key === "Enter" && !e.shiftKey) {

                        e.preventDefault();

                        handleSubmit();

                    }

                }}

            />

            <button onClick={handleSubmit}>

                <FaPaperPlane />

            </button>

        </div>

    )

}

export default InputBox;