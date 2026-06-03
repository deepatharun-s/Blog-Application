import {useState, useEffect} from "react";
import {useParams, useNavigate} from "react-router-dom";
import API from "../api";

function BlogForm() {

    const {id} = useParams();

    const [title, setTitle] = useState("");

    const [content, setContent] = useState("");

    // useEffect(()=>{
    //     if(id){
    //         const response=API.get(`blogs/${id}/`)
    //         setTitle(response.title.data)
    //         setContent(response.content.data)
    //     }
    // },[id])

    const saveBlog = async () => {

        if (id) {
            await API.put(
                `blogs/update/${id}/`,
                {
                    title,
                    content
                }
            );
        } else {
            await API.post(
                "blogs/",
                {
                    title,
                    content
                }
            );
        }

        window.location.href = "/";
    };

    return (
        <div>

            {id? <h2>Edit Blog</h2>:<h2>Create Blog</h2>}


            <input
                placeholder="Title"
                onChange={(e) =>
                    setTitle(e.target.value)
                }
            />

            <br/><br/>

            <textarea
                placeholder="Content"
                onChange={(e) =>
                    setContent(e.target.value)
                }
            />

            <br/><br/>

            <button onClick={saveBlog}>
                Save
            </button>

        </div>
    );
}

export default BlogForm;