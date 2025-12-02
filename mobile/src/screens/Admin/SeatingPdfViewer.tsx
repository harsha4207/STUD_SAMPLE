import React from 'react';
import { View, ActivityIndicator } from 'react-native';
import { WebView } from 'react-native-webview';
import { RouteProp, useRoute } from '@react-navigation/native';

type Params = {
  PDFViewer: {
    url: string;
  };
};

export const SeatingPdfViewer = () => {
  const route = useRoute<RouteProp<Params, 'PDFViewer'>>();
  return (
    <View style={{ flex: 1 }}>
      {!route.params?.url ? (
        <ActivityIndicator style={{ marginTop: 32 }} />
      ) : (
        <WebView source={{ uri: route.params.url }} />
      )}
    </View>
  );
};
