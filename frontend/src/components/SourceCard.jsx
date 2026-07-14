import "../styles/source.css";

function SourceCard({ source }) {

    return (

        <div className="source-card">

            <div className="source-header">

                <strong>
                    📄 Chunk {source.chunk_id}
                </strong>

            </div>

            <p>

                {source.text}

            </p>

        </div>

    );

}

export default SourceCard;