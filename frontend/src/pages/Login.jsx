import {useState} from "react";
import {Link} from "react-router-dom";
import API from "../api";

function Login() {
    const [username, setUsername] = useState("");

    const [password, setPassword] = useState("");

    const login = async () => {
        const response = await API.post("login/", {
                username,
                password,
            }
        );
        // console.log(response)

        localStorage.setItem("token",response.data.access);
        localStorage.setItem("user",username)

        window.location.href = "/";
    };
    return (
        <div>

            <h2>Login</h2>

            <input
                placeholder="Username"
                onChange={(e) =>
                    setUsername(e.target.value)
                }
            />

            <br/><br/>

            <input
                type="password"
                placeholder="Password"
                onChange={(e) =>
                    setPassword(e.target.value)
                }
            />

            <br/><br/>

            <button onClick={login}>
                Login
            </button>

            <p>
                New User?
                <Link to="/register">
                    Register Here
                </Link>
            </p>

        </div>
    );
}

export default Login;