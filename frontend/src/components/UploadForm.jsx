import { useState } from "react";
import API from "../services/api";

function UploadForm() {

  const [text, setText] = useState(null);
  const [audio, setAudio] = useState(null);
  const [image, setImage] = useState(null);

  const [loading, setLoading] = useState(false);

  const handleSubmit = async (e) => {

    e.preventDefault();

    if (!text || !audio || !image) {
      alert("Please upload all three files.");
      return;
    }

    const formData = new FormData();

    formData.append("text", text);
    formData.append("audio", audio);
    formData.append("image", image);

    try {

      setLoading(true);

      const response = await API.post(
        "/generate-json",
        formData,
        {
          responseType: "blob",
        }
      );

      const url = window.URL.createObjectURL(
        new Blob([response.data])
      );

      const link = document.createElement("a");

      link.href = url;

      link.setAttribute(
        "download",
        "merged_events.json"
      );

      document.body.appendChild(link);

      link.click();

      link.remove();

      alert("JSON downloaded successfully!");

    } catch (error) {

      console.log(error);

      alert("Something went wrong.");

    } finally {

      setLoading(false);

    }

  };

  return (

    <form onSubmit={handleSubmit}>

      <label>

        Text File

        <input
          type="file"
          accept=".txt"
          onChange={(e) => setText(e.target.files[0])}
        />

      </label>

      <label>

        Audio File

        <input
          type="file"
          accept=".mp3,.wav"
          onChange={(e) => setAudio(e.target.files[0])}
        />

      </label>

      <label>

        Image

        <input
          type="file"
          accept="image/*"
          onChange={(e) => setImage(e.target.files[0])}
        />

      </label>

      <button
        type="submit"
        disabled={loading}
      >

        {loading
          ? "Generating..."
          : "Generate JSON"}

      </button>

    </form>

  );
}

export default UploadForm;