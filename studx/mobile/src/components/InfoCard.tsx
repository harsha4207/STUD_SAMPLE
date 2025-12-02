import React from 'react';
import { View, Text, StyleSheet } from 'react-native';

interface Props {
  title: string;
  subtitle?: string;
}

export const InfoCard: React.FC<Props> = ({ title, subtitle }) => (
  <View style={styles.card}>
    <Text style={styles.title}>{title}</Text>
    {subtitle && <Text style={styles.subtitle}>{subtitle}</Text>}
  </View>
);

const styles = StyleSheet.create({
  card: { padding: 12, borderRadius: 12, borderWidth: 1, borderColor: '#e5e5e5', marginBottom: 12 },
  title: { fontWeight: '600', fontSize: 16 },
  subtitle: { color: '#666', marginTop: 4 },
});
