import React, { useState, useEffect } from "react";
import { Card, CardContent } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import { Checkbox } from "@/components/ui/checkbox";
import { Label } from "@/components/ui/label";
import { Input } from "@/components/ui/input";
import axios from "axios";


const TEST_ITEMS = [
  "Voltage Test",
  "Current Test",
  "Temperature Test",
  "Functional Test",
  "Visual Inspection"
];

export default function TestFlowConfigurator() {
  const [selectedTests, setSelectedTests] = useState<string[]>([]);
  const [batchNumber, setBatchNumber] = useState("");
  const [testerId, setTesterId] = useState("");
  const [numProducts, setNumProducts] = useState(1);
  const [results, setResults] = useState<any[]>([]);

  const toggleTestItem = (item: string) => {
    setSelectedTests((prev) =>
      prev.includes(item)
        ? prev.filter((i) => i !== item)
        : [...prev, item]
    );
  };

  const handleSubmit = async () => {
    if (!batchNumber || !testerId || selectedTests.length === 0) {
      alert("Please fill all fields and select at least one test.");
      return;
    }

    const payload = {
      batch_number: batchNumber,
      tester_id: testerId,
      num_products: numProducts,
      enabled_tests: selectedTests
    };

    try {
      // Step 1 – configure test flow
      await axios.post("http://localhost:8000/test-config", payload);

      // Step 2 – run tests
      const runResponse = await axios.post("http://localhost:8000/run-tests/batch", {
        batch_number: batchNumber
      });

      setResults(runResponse.data);
    } catch (error) {
      alert("Failed to configure or run tests.");
      console.error(error);
    }
  };

  useEffect(() => {
    const fetchResults = async () => {
      const res = await fetch(`/get_batch_results/${batchNumber}`);
      const data = await res.json();
      setResults(data);
    };

    fetchResults(); // Initial load
    const interval = setInterval(fetchResults, 2000); // Poll every 2 sec
    return () => clearInterval(interval); // Cleanup
  }, [batchNumber]);


  return (
      <div className="p-6 max-w-xl mx-auto space-y-6">
        <h1 className="text-2xl font-bold">Configure Test Flow</h1>
        <Card>
          <CardContent className="p-4 space-y-4">
            <Input
                placeholder="Batch Number"
                value={batchNumber}
                onChange={(e) => setBatchNumber(e.target.value)}
            />
            <Input
                placeholder="Tester ID"
                value={testerId}
                onChange={(e) => setTesterId(e.target.value)}
            />
            <Input
                type="number"
                placeholder="Number of Products"
                value={numProducts}
                onChange={(e) => setNumProducts(Number(e.target.value))}
            />

            {TEST_ITEMS.map((item) => (
                <div key={item} className="flex items-center space-x-3">
                  <Checkbox
                      id={item}
                      checked={selectedTests.includes(item)}
                      onCheckedChange={() => toggleTestItem(item)}
                  />
                  <Label htmlFor={item}>{item}</Label>
                </div>
            ))}

            <Button onClick={handleSubmit} className="mt-4 w-full">
              Start Test
            </Button>
          </CardContent>
        </Card>

        <table className="min-w-full border border-gray-300">
          <thead>
          <tr className="bg-gray-100">
            <th className="border px-4 py-2">Product Serial Number</th>
            <th className="border px-4 py-2">Cell ID</th>
            <th className="border px-4 py-2">Tester ID</th>
            <th className="border px-4 py-2">Overall Status</th>
            <th className="border px-4 py-2">Voltage Test</th>
            <th className="border px-4 py-2">Current Test</th>
            <th className="border px-4 py-2">Temperature Test</th>
            <th className="border px-4 py-2">Functional Test</th>
            <th className="border px-4 py-2">Visual Inspection</th>
          </tr>
          </thead>
          <tbody>
          {results.map((item, index) => (
              <tr key={index}>
                <td className="border px-4 py-2">{item.product_serial_number}</td>
                <td className="border px-4 py-2">{item.cell_id}</td>
                <td className="border px-4 py-2">{item.tester_id}</td>
                <td className="border px-4 py-2">{item.overall_status}</td>
                <td className="border px-4 py-2">{item.results["Voltage Test"]}</td>
                <td className="border px-4 py-2">{item.results["Current Test"]}</td>
                <td className="border px-4 py-2">{item.results["Temperature Test"]}</td>
                <td className="border px-4 py-2">{item.results["Functional Test"]}</td>
                <td className="border px-4 py-2">{item.results["Visual Inspection"]}</td>
              </tr>
          ))}
          </tbody>
        </table>

        {results.length > 0 && (
            <div className="mt-6">
              <h2 className="text-lg font-semibold">Test Results</h2>
              <pre className="bg-gray-100 p-4 rounded">
            {JSON.stringify(results, null, 2)}
          </pre>
            </div>
        )}
      </div>
  );
}

