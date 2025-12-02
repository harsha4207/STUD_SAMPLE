import React from 'react';
import { View, Text, StyleSheet, FlatList, Button } from 'react-native';
import { useNavigation } from '@react-navigation/native';

const duties = [
  { id: '1', hall: 'H1', slot: '9:00 AM', status: 'Pending' },
  { id: '2', hall: 'H2', slot: '1:00 PM', status: 'Pending' },
];

export const DutyDashboard = () => {
  const navigation = useNavigation<any>();
  return (
    <View style={styles.container}>
      <Text style={styles.title}>Duty Dashboard</Text>
      <FlatList
        data={duties}
        keyExtractor={(item) => item.id}
        renderItem={({ item }) => (
          <View style={styles.card}>
            <Text>{item.hall}</Text>
            <Text>{item.slot}</Text>
            <Text>{item.status}</Text>
          </View>
        )}
      />
      <Button title="Open QR Scanner" onPress={() => navigation.navigate('QrScanner')} />
    </View>
  );
};

const styles = StyleSheet.create({
  container: { flex: 1, padding: 16 },
  title: { fontSize: 22, fontWeight: '600', marginBottom: 16 },
  card: { padding: 12, borderWidth: 1, borderColor: '#ddd', borderRadius: 8, marginBottom: 12 },
});
