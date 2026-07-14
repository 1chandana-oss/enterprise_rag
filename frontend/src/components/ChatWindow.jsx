import { useEffect, useRef } from "react";

import Message from "./Message";
import LoadingSpinner from "./LoadingSpinner";

function ChatWindow({ messages, loading }) {

    const bottomRef = useRef(null);

    useEffect(() => {

        bottomRef.current?.scrollIntoView({
            behavior: "smooth"
        });

    }, [messages, loading]);

    return (

        <div className="chat-window">

            {messages.map((msg, index) => (

                <Message
                    key={index}
                    sender={msg.sender}
                    text={msg.text}
                />

            ))}

            {loading && <LoadingSpinner />}

            <div ref={bottomRef}></div>

        </div>

    );

}

export default ChatWindow;