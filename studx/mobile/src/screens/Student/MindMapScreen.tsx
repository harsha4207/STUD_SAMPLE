import React from 'react';
import { View, Text, TextInput, Button, StyleSheet, TouchableOpacity } from 'react-native';
import { apiClient } from '../../api/apiClient';

export const MindMapScreen = () => {
  const [topic, setTopic] = React.useState('Explain QR flow');
  const [response, setResponse] = React.useState<any>(null);
  const [collapsed, setCollapsed] = React.useState(true);

  const handleGenerate = async () => {
    const result = await apiClient.post('/learnagentx/generate', { topic });
    setResponse(result.data);
  };

  return (
    <View style={styles.container}>
      <Text style={styles.title}>LearnAgentX Mind Map</Text>
      <TextInput style={styles.input} placeholder="Topic" value={topic} onChangeText={setTopic} />
      <Button title="Generate" onPress={handleGenerate} />
      {response && (
        <View style={styles.card}>
          <Text style={styles.summary}>{response.summary_50}</Text>
          <TouchableOpacity onPress={() => setCollapsed((prev) => !prev)}>
            <Text style={styles.toggle}>{collapsed ? 'Show Key Points' : 'Hide Key Points'}</Text>
          </TouchableOpacity>
          {!collapsed && response.key_points?.map((point: string) => <Text key={point}>• {point}</Text>)}
          <Text style={styles.section}>MCQ</Text>
          <Text>{response.micro_mcq?.question}</Text>
          {response.micro_mcq?.options?.map((opt: string) => (
            <Text key={opt}>- {opt}</Text>
          ))}
        </View>
      )}
    </View>
  );
};

const styles = StyleSheet.create({
  container: { flex: 1, padding: 16 },
  title: { fontSize: 24, fontWeight: '600', marginBottom: 12 },
  input: { borderWidth: 1, borderColor: '#ccc', padding: 10, borderRadius: 8, marginBottom: 12 },
  card: { padding: 12, borderWidth: 1, borderColor: '#ddd', borderRadius: 8, marginTop: 16 },
  summary: { fontWeight: '500', marginBottom: 8 },
  toggle: { color: '#1b6ef3', marginVertical: 8 },
  section: { marginTop: 12, fontWeight: '600' },
});
