import React from 'react';
import { View, Text, StyleSheet, Alert } from 'react-native';
import { CameraView, useCameraPermissions } from 'expo-camera';
import { apiClient } from '../../api/apiClient';

export const QrScannerScreen = () => {
  const [permission, requestPermission] = useCameraPermissions();
  const [scanned, setScanned] = React.useState(false);

  React.useEffect(() => {
    if (!permission?.granted) {
      requestPermission();
    }
  }, [permission, requestPermission]);

  const handleScan = async (result: any) => {
    if (scanned) return;
    setScanned(true);
    try {
      const payload = JSON.parse(result.data);
      await apiClient.post('/faculty/qr-scan', payload);
      Alert.alert('Attendance', 'QR recorded');
    } catch (err) {
      Alert.alert('Error', 'Failed to submit QR');
    } finally {
      setTimeout(() => setScanned(false), 2000);
    }
  };

  if (!permission) {
    return <View style={styles.center}><Text>Requesting camera permission...</Text></View>;
  }

  if (!permission.granted) {
    return (
      <View style={styles.center}>
        <Text>Please grant camera access.</Text>
      </View>
    );
  }

  return (
    <View style={{ flex: 1 }}>
      <CameraView style={{ flex: 1 }} facing="back" barcodeScannerSettings={{ barcodeTypes: ['qr'] }} onBarcodeScanned={handleScan}>
        <View style={styles.overlay}>
          <Text style={styles.instructions}>Align the QR inside the frame</Text>
        </View>
      </CameraView>
    </View>
  );
};

const styles = StyleSheet.create({
  center: { flex: 1, justifyContent: 'center', alignItems: 'center' },
  overlay: { flex: 1, justifyContent: 'flex-end', padding: 24, backgroundColor: 'rgba(0,0,0,0.2)' },
  instructions: { color: '#fff', textAlign: 'center', marginBottom: 20, fontSize: 16 },
});
