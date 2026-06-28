import UploadForm from "./components/UploadForm";

function App() {
  return (
    <div className="container">

      <h1>🎬ReLive AI</h1>

      <p>
        Upload a <b>Text File</b>, <b>Audio File</b>, and
        <b> Image</b>. The system analyzes all three inputs,
        extracts events, and generates a merged JSON file
        for Relive AI creation.
      </p>

      <UploadForm />

    </div>
  );
}

export default App;