import React, { useEffect, useState } from "react";

import axios from "axios";

const BookList = () => {
  const [libros, setLibros] = useState([]);

  axios
    .get("http://localhost:8000/api/libros/")
    .then((response) => {
      setLibros(response.data);
    })
    .catch((error) => {
      console.error("no se puede conectar", error);
    });

  return (
    <div>
      <h1>Lista de libros</h1>

      {libros.length > 0 ? (
        <div>
          {libros.map((libro) => (
            <ul>
              {libro.titulo} {libro.fecha_publicacion} <a href="">estado</a>
            </ul>
          ))}
        </div>
      ) : (
        <p>no hay libros</p>
      )}
    </div>
  );
};

export default BookList;
