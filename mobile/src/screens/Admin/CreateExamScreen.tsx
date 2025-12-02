import React from 'react';
import { View, Text, TextInput, Button, StyleSheet, Alert } from 'react-native';
import { apiClient } from '../../api/apiClient';

export const CreateExamScreen = () => {
  const [name, setName] = React.useState('Midterm Demo');
  const [halls, setHalls] = React.useState('H1,H2');

  const handleCreate = async () => {
    const response = await apiClient.post('/admin/create-exam', {
      name,
      halls: halls.split(',').map((h) => h.trim()),
    });
    Alert.alert('Exam Created', `ID: ${response.data.exam_id}`);
  };

  return (
    <View style={styles.container}>
      <Text style={styles.title}>Create Exam</Text>
      <TextInput style={styles.input} placeholder="Name" value={name} onChangeText={setName} />
      <TextInput style={styles.input} placeholder="Halls" value={halls} onChangeText={setHalls} />
      <Button title="Create" onPress={handleCreate} />
    </View>
  );
};

const styles = StyleSheet.create({
  container: { flex: 1, padding: 16 },
  title: { fontSize: 22, fontWeight: '600', marginBottom: 16 },
  input: { borderWidth: 1, borderColor: '#ccc', padding: 10, borderRadius: 8, marginBottom: 12 },
});
