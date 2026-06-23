
import React, { useState, useEffect } from 'react';
import axios from 'axios';
import { useNavigate } from 'react-router-dom';
import './App.css'



const API_URL = import.meta.env.VITE_API_URL || "http://localhost:8000/api_files/";


function App() {
 /* const [files, setFiles] = useState([]); // Состояние для списка файлов
  const [loading, setLoading] = useState(true); // Состояние загрузки

  useEffect(() => {
    // Запрос к вашему API на сервере
    fetch('http://127.0.0.1:8000/api_files/files/')
      .then((response) => response.json())
      .then((data) => {
        setFiles(data); // Сохраняем полученные данные в стейт
        setLoading(false);
      })
      .catch((error) => console.error('Ошибка загрузки файлов:', error));
  }, []);

  if (loading) return <div>Загрузка файлов...</div>*/

  const [file, setFile] = useState(null);
  const [message, setMessage] = useState('');

  // Сохраняем выбранный файл в стейт
  const handleFileChange = (e) => {
    if (e.target.files) {
      setFile(e.target.files[0]);
    }
  };
  console.log(file)


  // Обработчик отправки формы
  const handleSubmit = async (e) => {
    e.preventDefault();

    if (!file) {
      setMessage('Пожалуйста, выберите файл.');
      return;
    }

    // Создаем FormData для упаковки файла
    const formData = new FormData();
    formData.append('file', file);
    // 'file' — имя поля на сервере
    console.log(formData.get('file'))
    try {
      setMessage('Отправка...');
      
      // Отправляем на сервер
      const response = await fetch('http://localhost:8000/api_files/upload/', {
        method: 'POST',
        headers:{'Authorization':'ef1e0f24a69d1f1d661c72cf4cd7d0430d587395'},
        body:formData,
        
        // Заголовки Content-Type указывать не нужно, 
        // браузер установит их автоматически вместе с boundary
      });

      if (response.ok) {
        setMessage('Файл успешно загружен!');
      } else {
        setMessage('Ошибка при загрузке файла.');
      }
    } catch (error) {
      console.error('Ошибка:', error);
      setMessage('Ошибка сети или сервера.');
    }
  };




   return (
  
    /* <div className="file-list">
      <h2>Список файлов</h2>
      <ul>
        {files.map((file) => (
          <li key={file.id}>
            
            /*<a href={file.url} target="_blank" rel="noopener noreferrer">
              {file.name}
            </a>
          </li>
        ))}
      </ul>
    </div>*/
     <form onSubmit={handleSubmit}>
      <input 
        type="file" 
        onChange={handleFileChange} 
        // Ограничение на типы файлов (опционально)
      />
      <button type="submit">Загрузить</button>
      <p>{message}</p>
    </form> 
  )
       
      
      
    
    
  
}
     
export default App
