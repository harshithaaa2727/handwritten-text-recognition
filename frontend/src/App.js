import React, { useState } from 'react';

export default function App() {
  const [selectedFile, setSelectedFile] = useState(null);
  const [selectedFileURL, setSelectedFileURL] = useState('');
  const [recognizedText, setRecognizedText] = useState('');
  const [loading, setLoading] = useState(false);

  const pastelYellow = '#fff9db';
  const buttonYellow = '#fff2a6';
  const buttonHover = '#fff67a';

  const cuteFont = "'Comic Sans MS', cursive, sans-serif";

  const handleFileChange = (e) => {
    if (e.target.files && e.target.files.length > 0) {
      setSelectedFile(e.target.files[0]);
      setSelectedFileURL(URL.createObjectURL(e.target.files[0]));
      setRecognizedText('');
    }
  };

  const handleUpload = async () => {
    if (!selectedFile) return;
    setLoading(true);
    setRecognizedText('');
    const formData = new FormData();
    formData.append('file', selectedFile);

    try {
      const response = await fetch('http://127.0.0.1:8000/recognize', {
        method: 'POST',
        body: formData,
      });
      const data = await response.json();
      setRecognizedText(data.recognized_text);
    } catch (err) {
      setRecognizedText('Error recognizing text');
    }
    setLoading(false);
  };

  return (
    <div
      style={{
        backgroundColor: pastelYellow,
        minHeight: '100vh',
        padding: '2rem',
        fontFamily: cuteFont,
        color: '#666',
        textAlign: 'center',
      }}
    >
      <h1 style={{ color: '#e6c25c', marginBottom: '2rem' }}>
        Handwritten Text Recognition
      </h1>

      <label
        htmlFor="fileInput"
        style={{
          backgroundColor: buttonYellow,
          borderRadius: '20px',
          padding: '0.75rem 2rem',
          cursor: 'pointer',
          fontFamily: cuteFont,
          fontSize: '1.1rem',
          display: 'inline-block',
          marginBottom: '1rem',
          userSelect: 'none',
          transition: 'background-color 0.3s',
        }}
        onMouseOver={(e) => (e.currentTarget.style.backgroundColor = buttonHover)}
        onMouseOut={(e) => (e.currentTarget.style.backgroundColor = buttonYellow)}
      >
        {selectedFile ? 'Change File' : 'Choose File'}
      </label>

      <input
        type="file"
        id="fileInput"
        accept="image/*"
        onChange={handleFileChange}
        style={{ display: 'none' }}
      />

      <br />

      {selectedFileURL && (
        <img
          src={selectedFileURL}
          alt="Selected"
          style={{ maxWidth: '300px', margin: '1rem auto', borderRadius: '15px' }}
        />
      )}

      <button
        onClick={handleUpload}
        disabled={!selectedFile || loading}
        style={{
          backgroundColor: buttonYellow,
          border: 'none',
          padding: '0.75rem 2rem',
          borderRadius: '20px',
          cursor: selectedFile && !loading ? 'pointer' : 'not-allowed',
          fontFamily: cuteFont,
          fontSize: '1.2rem',
          transition: 'background-color 0.3s',
          marginTop: '1rem',
          marginBottom: '2rem',
        }}
        onMouseOver={(e) => {
          if (!loading && selectedFile) e.currentTarget.style.backgroundColor = buttonHover;
        }}
        onMouseOut={(e) => {
          e.currentTarget.style.backgroundColor = buttonYellow;
        }}
      >
        {loading ? 'Recognizing...' : 'Upload & Recognize'}
      </button>

      <div
        style={{
          maxWidth: '600px',
          margin: '0 auto',
          padding: '1rem',
          backgroundColor: '#fffbea',
          borderRadius: '15px',
          boxShadow: '0 2px 5px rgba(0,0,0,0.1)',
          minHeight: '100px',
          fontSize: '1.2rem',
          whiteSpace: 'pre-wrap',
          wordWrap: 'break-word',
        }}
      >
        {recognizedText || 'Recognition result will appear here.'}
      </div>
    </div>
  );
}
