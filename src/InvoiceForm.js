import { useState } from "react";

function InvoiceForm() {
  const [data, setData] = useState({
    invoice_number: "",
    seller: "",
    buyer: "",
    amount_ht: 0,
    vat_rate: 0.2,
  });

  const handleSubmit = async () => {
    const res = await fetch("http://localhost:8000/generate-invoice", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify(data),
    });

    const result = await res.json();
    alert("Facture générée : " + result.file);
  };

  return (
    <div>
      <input
        placeholder="Numéro facture"
        onChange={(e) => setData({ ...data, invoice_number: e.target.value })}
      />

      <input
        placeholder="Client"
        onChange={(e) => setData({ ...data, buyer: e.target.value })}
      />

      <button onClick={handleSubmit}>Générer Factur-X</button>
    </div>
  );
}

export default InvoiceForm;
