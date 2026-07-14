import { FaRobot } from "react-icons/fa";

import "../styles/header.css";

function Header(){

    return(

        <header className="header">

            <FaRobot className="robot"/>

            <div>

                <h1>Enterprise Research Assistant</h1>

                <p>
                    Ask questions about your research papers
                </p>

            </div>

        </header>

    )

}

export default Header;