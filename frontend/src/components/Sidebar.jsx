import UploadButton from "./UploadButton";
import "../styles/sidebar.css";
import ChatHistory from "./ChatHistory";

function Sidebar({
    papers,
    selectedPaper,
    onSelectPaper,
    onUpload,
    uploading,
    history,
    onSelectChat,
}) {
    return (
        <div className="sidebar">

            <h2>📂 Papers</h2>

            {papers.length === 0 ? (
                <p>No papers uploaded</p>
            ) : (
                papers.map((paper) => (
                    <button
                        key={paper}
                        className={
                            selectedPaper === paper
                                ? "paper active"
                                : "paper"
                        }
                        onClick={() => onSelectPaper(paper)}
                    >
                        📄 {paper}
                    </button>
                ))
            )}

            <hr />

            <UploadButton
                onUpload={onUpload}
                uploading={uploading}
            />
            <hr />

            <ChatHistory

                history={history}

                onSelect={onSelectChat}

            />

        </div>
    );
}

export default Sidebar;