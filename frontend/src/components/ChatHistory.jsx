import "../styles/history.css";

function ChatHistory({

    history,

    onSelect

}){

    return(

        <>

        <h3>💬 Conversations</h3>

        {

            history.map((chat,index)=>(

                <button

                    key={index}

                    className="history-item"

                    onClick={()=>onSelect(index)}

                >

                    {chat.question}

                </button>

            ))

        }

        </>

    )

}

export default ChatHistory;