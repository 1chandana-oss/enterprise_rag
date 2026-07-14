import ReactMarkdown from "react-markdown";
import "./../styles/chat.css";

function Message({ sender, text }) {

  return (

    <div className={`message ${sender}`}>

      <div className="avatar">
        {sender === "user" ? "👤" : "🤖"}
      </div>

      <div className="bubble">

        <ReactMarkdown>

          {text}

        </ReactMarkdown>

      </div>

    </div>

  );

}

export default Message;