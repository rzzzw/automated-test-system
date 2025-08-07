import React, { useState } from "react";
import { Card, CardContent } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import { Checkbox } from "@/components/ui/checkbox";
import { Label } from "@/components/ui/label";
import axios from "axios";

const TEST_ITEMS = [
  "Voltage Test",
  "Current Test",
  "Temperature Test",
  "Functional Test",
  "Visual Inspection"
];

export default function TestFlowConfigurator() {
  const [selectedTests, setSelectedTests] = useState([]);

  const toggleTestItem = (item) => {
    setSelectedTests((prev) =>
      prev.includes(item)
        ? prev.filter((i) => i !== item)
        : [...prev, item]
    );
  };

  const handleSubmit = async () => {
    const payload = {
      batch_number: "BATCH001",
      tester_id: "T-001",
      cell_id: "C-02",
      test_program: "Standard A",
      enabled_tests: selectedTests
    };

    try {
      const response = await axios.post("http://localhost:8000/test-config", payload);
      alert("Configuration sent successfully!");
    } catch (error) {
      alert("Failed to send configuration.");
      console.error(error);
    }
  };

  return (
    <div className="p-6 max-w-xl mx-auto space-y-6">
      <h1 className="text-2xl font-bold">Configure Test Flow</h1>
      <Card>
        <CardContent className="p-4 space-y-4">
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
    </div>
  );
}
