import React from 'react';
import { View, Text, TextInput, Button, StyleSheet, Linking } from 'react-native';
import * as WebBrowser from 'expo-web-browser';
import { apiClient } from '../../api/apiClient';

export const HallTicketScreen = () => {
  const [examId, setExamId] = React.useState('1');
  const [studentId, setStudentId] = React.useState('A1');
  const [ticketUrl, setTicketUrl] = React.useState<string | null>(null);

  const fetchTicket = async () => {
    const response = await apiClient.get(`/student/hall-ticket/${examId}/${studentId}`);
    setTicketUrl(response.data.pdf_url);
  };

  const openPdf = async () => {
    if (!ticketUrl) return;
    const supported = await Linking.canOpenURL(ticketUrl);
    if (supported) {
      await Linking.openURL(ticketUrl);
      return;
    }
    await WebBrowser.openBrowserAsync(ticketUrl);
  };

  return (
    <View style={styles.container}>
      <Text style={styles.title}>Hall Ticket</Text>
      <TextInput style={styles.input} placeholder="Exam ID" value={examId} onChangeText={setExamId} />
      <TextInput style={styles.input} placeholder="Student ID" value={studentId} onChangeText={setStudentId} />
      <Button title="Fetch" onPress={fetchTicket} />
      {ticketUrl && <Button title="Open PDF" onPress={openPdf} />}
    </View>
  );
};

const styles = StyleSheet.create({
  container: { flex: 1, padding: 16 },
  title: { fontSize: 24, fontWeight: '600', marginBottom: 16 },
  input: { borderWidth: 1, borderColor: '#ccc', marginBottom: 12, padding: 10, borderRadius: 8 },
});
