import { useRef } from "react";

function UploadButton({ onUpload, uploading }) {

    const fileInput = useRef();

    function handleClick() {
        fileInput.current.click();
    }

    function handleFile(event) {

        const file = event.target.files[0];

        if (file) {
            onUpload(file);
        }

    }

    return (

        <>
            <button
                onClick={handleClick}
                disabled={uploading}
            >

                {uploading ? "Uploading..." : "📄 Upload PDF"}

            </button>

            <input
                type="file"
                accept=".pdf"
                ref={fileInput}
                onChange={handleFile}
                hidden
            />
        </>

    );

}

export default UploadButton;