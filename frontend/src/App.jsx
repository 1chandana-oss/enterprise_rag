import { useState } from "react";

import Header from "./components/Header";
import ChatWindow from "./components/ChatWindow";
import InputBox from "./components/InputBox";
import LoadingSpinner from "./components/LoadingSpinner";
import SourceCard from "./components/SourceCard";
import UploadButton from "./components/UploadButton";
import api from "./services/api";
import Sidebar from "./components/Sidebar";

import "./styles/app.css";
import "./styles/input.css";

function App() {

  const [messages, setMessages] = useState([]);
  const [loading, setLoading] = useState(false);
  const [sources, setSources] = useState([]);
  const [uploading, setUploading] = useState(false);
  const [uploadStatus, setUploadStatus] = useState("");
  const [papers, setPapers] = useState([]);
  const [selectedPaper, setSelectedPaper] = useState("");
  const [chatHistory, setChatHistory] = useState([]);
  const [currentChat, setCurrentChat] = useState(0);

  async function sendQuestion(question) {

    // Add user message
    setMessages(prev => [
      ...prev,
      {
        sender: "user",
        text: question
      }
    ]);
    setLoading(true);
    try {

      const response = await api.post("/ask", {
        question
      });
      setSources(response.data.sources);

      setMessages(prev => [
        ...prev,
        {
          sender: "assistant",
          text: response.data.answer
        }
      ]);
      setChatHistory(prev => [
    ...prev,
    {
        question,
        answer: response.data.answer,
        date: new Date().toLocaleString()
    }
]);
      setLoading(false);

    }

    catch {
      setLoading(false);

      setMessages(prev => [
        ...prev,
        {
          sender: "assistant",
          text: "Unable to connect to the backend."
        }
      ]);

    }

  }

  async function uploadPDF(file) {

    const formData = new FormData();

    formData.append("file", file);

    try {

        setUploading(true);
        setUploadStatus("Uploading PDF...");

        await api.post("/upload", formData);

        setUploadStatus("✅ PDF indexed successfully!");

        setPapers(prev => [...prev, file.name]);

        setSelectedPaper(file.name);

    }

    catch (err) {

        setUploadStatus("❌ Upload failed.");

    }

    finally {

        setUploading(false);

    }

}
  return (

<div className="app">

    <Header/>
    <UploadButton
    onUpload={uploadPDF}
    uploading={uploading}
/>
   {uploadStatus && (

    <p
        style={{
            marginTop:10,
            color:"#2563eb",
            fontWeight:"bold"
        }}
    >
        {uploadStatus}
    </p>

)}
    <div className="main">

    <Sidebar

    papers={papers}

    selectedPaper={selectedPaper}

    onSelectPaper={setSelectedPaper}

    onUpload={uploadPDF}

    uploading={uploading}

    history={chatHistory}

    onSelectChat={setCurrentChat}

/>
<div className="left-panel">

    <div className="paper-header">

        <h2>

            {selectedPaper
                ? `📄 ${selectedPaper}`
                : "📄 No paper selected"}

        </h2>

    </div>

    <ChatWindow
        messages={messages}
        loading={loading}
    />

</div>
    <div className="right-panel">

        <h2>📚 Retrieved Sources</h2>

        {sources.length === 0 ? (

            <p>Ask a question to view sources.</p>

        ) : (

            sources.map((source)=>(

                <SourceCard
                    key={source.chunk_id}
                    source={source}
                />

            ))

        )}

    </div>

</div>

    <div className="footer">

        <InputBox
            onSend={sendQuestion}
        />

    </div>

</div>

)

}

export default App;