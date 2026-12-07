import { useEffect, useState } from "react";

function App() {

  const [nombre, setNombre] = useState("");
  const [area, setArea] = useState("");
  const [descripcion, setDescripcion] = useState("");
  const [cantidad, setCantidad] = useState("");

  const [lotes, setLotes] = useState([]);

  const obtenerLotes = async () => {
    const res = await fetch("http://127.0.0.1:8000/api/lotes");
    const data = await res.json();
    setLotes(data);
  };

  useEffect(() => {
    obtenerLotes();
  }, []);

  const guardarLote = async () => {

    const nuevoLote = {
      nombre_cultivo: nombre,
      area_m2: Number(area),
      descripcion: descripcion,
      cantidad_semillas: Number(cantidad)
    };

    const res = await fetch(
      "http://127.0.0.1:8000/api/lotes",
      {
        method: "POST",
        headers: {
          "Content-Type": "application/json"
        },
        body: JSON.stringify(nuevoLote)
      }
    );

    if (res.ok) {

      setNombre("");
      setArea("");
      setDescripcion("");
      setCantidad("");

      obtenerLotes();
    }
  };

  const eliminarLote = async (id) => {

    await fetch(
      `http://127.0.0.1:8000/api/lotes/${id}`,
      {
        method: "DELETE"
      }
    );

    obtenerLotes();
  };

  return (
    <div style={{ padding: "20px" }}>

      <h1>Registro de Lotes de Semillas</h1>

      <input
        type="text"
        placeholder="Nombre cultivo"
        value={nombre}
        onChange={(e) => setNombre(e.target.value)}
      />

      <br /><br />

      <input
        type="number"
        placeholder="Área m²"
        value={area}
        onChange={(e) => setArea(e.target.value)}
      />

      <br /><br />

      <input
        type="text"
        placeholder="Descripción"
        value={descripcion}
        onChange={(e) => setDescripcion(e.target.value)}
      />

      <br /><br />

      <input
        type="number"
        placeholder="Cantidad semillas"
        value={cantidad}
        onChange={(e) => setCantidad(e.target.value)}
      />

      <br /><br />

      <button onClick={guardarLote}>
        Guardar
      </button>

      <hr />

      <h2>Lotes Registrados</h2>

      {lotes.map((lote) => (
        <div key={lote.id}>

          <p>
            <strong>{lote.nombre_cultivo}</strong>
          </p>

          <p>Área: {lote.area_m2}</p>

          <p>Descripción: {lote.descripcion}</p>

          <p>Cantidad: {lote.cantidad_semillas}</p>

          <button
            onClick={() => eliminarLote(lote.id)}
          >
            Eliminar
          </button>

          <hr />

        </div>
      ))}

    </div>
  );
}

export default App;