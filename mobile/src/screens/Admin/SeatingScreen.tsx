import React from 'react';
import { View, Text, TextInput, Button, StyleSheet, FlatList, TouchableOpacity } from 'react-native';
import { apiClient } from '../../api/apiClient';
import { useNavigation } from '@react-navigation/native';

const SAMPLE_DEPT_A = [
  { student_id: 'A1', name: 'Anita Rao', dept: 'DeptA' },
  { student_id: 'A2', name: 'Rahul Jain', dept: 'DeptA' },
];

const SAMPLE_DEPT_B = [
  { student_id: 'B1', name: 'Meera Iyer', dept: 'DeptB' },
  { student_id: 'B2', name: 'Farhan Sha', dept: 'DeptB' },
];

export const SeatingScreen = () => {
  const [examId, setExamId] = React.useState('1');
  const [halls, setHalls] = React.useState('H1,H2');
  const [pdfs, setPdfs] = React.useState<string[]>([]);
  const navigation = useNavigation<any>();

  const handleGenerate = async () => {
    const form = new FormData();
    form.append('exam_id', examId);
    form.append('halls', halls);
    form.append('dept_a_json', JSON.stringify(SAMPLE_DEPT_A));
    form.append('dept_b_json', JSON.stringify(SAMPLE_DEPT_B));
    const response = await apiClient.post('/admin/generate-seating', form, {
      headers: { 'Content-Type': 'multipart/form-data' },
    });
    setPdfs(response.data.pdfs || []);
  };

  return (
    <View style={styles.container}>
      <Text style={styles.title}>Seating Generator</Text>
      <TextInput placeholder="Exam ID" style={styles.input} value={examId} onChangeText={setExamId} />
      <TextInput placeholder="Halls" style={styles.input} value={halls} onChangeText={setHalls} />
      <Button title="Generate" onPress={handleGenerate} />
      <FlatList
        data={pdfs}
        keyExtractor={(item) => item}
        renderItem={({ item }) => (
          <TouchableOpacity onPress={() => navigation.navigate('PDFViewer', { url: item })}>
            <Text style={styles.link}>{item}</Text>
          </TouchableOpacity>
        )}
      />
      <Button title="Create Exam" onPress={() => navigation.navigate('CreateExam')} />
    </View>
  );
};

const styles = StyleSheet.create({
  container: { flex: 1, padding: 16 },
  title: { fontSize: 20, fontWeight: '600', marginBottom: 12 },
  input: { borderWidth: 1, borderColor: '#ccc', padding: 8, borderRadius: 8, marginBottom: 8 },
  link: { color: '#1b6ef3', marginVertical: 8 },
});
