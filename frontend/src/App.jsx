import {BrowserRouter, Routes, Route} from "react-router-dom";

import Home from "./pages/Home";
import Register from "./pages/Register";
import BlogForm from "./pages/BlogForm";
import Login from "./pages/Login";

function App() {

    return (
        <BrowserRouter>

            <Routes>

                <Route
                    path="/"
                    element={<Home/>}
                />

                <Route
                    path="/login"
                    element={<Login/>}
                />

                <Route
                    path="/register"
                    element={<Register/>}
                />

                <Route
                    path="/create"
                    element={<BlogForm/>}
                />

                <Route
                    path="/update/:id"
                    element={<BlogForm/>}
                />

            </Routes>
        </BrowserRouter>

    );
}

export default App;


