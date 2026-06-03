import {useEffect, useState} from "react";
import API from "../api";
import {Link} from "react-router-dom";
import moment from "moment";


function Home() {
    const [blogs, setBlogs] = useState([]);

    const [page, setPage] = useState(1);

    const [totalPages, setTotalPages] = useState(1);

    const token = localStorage.getItem("token");

    const user=localStorage.getItem("user");

    const getBlogs = async () => {
        const response = await API.get(`blogs/?page=${page}`);
        setBlogs(response.data.results);

        setTotalPages(Math.ceil(response.data.count / 5));
    };

    const deleteBlog = async(userid)=> {
        const response = await API.delete(`blogs/delete/${userid}/`)
        getBlogs()
    }

    useEffect(() => {
        getBlogs();
    }, [page]);

    const logout = () => {
        localStorage.removeItem("token")
        localStorage.removeItem("user")
        window.location.reload();
    };
    return (
        <div>

            <div>
                <h2>Blog Application</h2>

                <div>
                    {!token ? (
                        <>
                            <Link to="/login">Login</Link>
                        </>
                    ) : (
                        <>
                            <Link to="/create">New Post</Link>
                            {" | "}
                            <span>Hi {user}</span>
                            {' | '}
                            <button onClick={logout}>
                                Logout
                            </button>
                        </>
                    )}
                </div>
            </div>


            {blogs.map((blog) => (
                <div
                    key={blog.id}
                >
                    <h3>{blog.title}</h3>
                    <p>{blog.content}</p>
                    <p>By {blog.author} - <span>{moment(blog.created_at).format("DD MMM YYYY")}</span></p>
                    {token && (user===blog.author) &&(
                        <>
                            <Link to={`/update/${blog.id}`}>
                                Edit
                            </Link>
                            {"  "}

                            <button
                                onClick={()=>deleteBlog(blog.id)}
                            >
                                Delete
                            </button>
                        </>
                    )}
                    <hr/>
                </div>
            ))}
            <div>
                <button
                    disabled={page === 1}
                    onClick={() => setPage(page - 1)}
                >
                    Prev
                </button>

                <span>
                {`Page - ${page} of ${totalPages}`}
                </span>

                <button
                    disabled={page === totalPages}
                    onClick={() => setPage(page + 1)}
                >
                    Next
                </button>
            </div>
        </div>
    );
}

export default Home;