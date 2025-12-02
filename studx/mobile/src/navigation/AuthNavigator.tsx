import React from 'react';
import { createNativeStackNavigator } from '@react-navigation/native-stack';
import { createBottomTabNavigator } from '@react-navigation/bottom-tabs';
import { Button } from 'react-native';
import { SeatingScreen } from '../screens/Admin/SeatingScreen';
import { CreateExamScreen } from '../screens/Admin/CreateExamScreen';
import { SeatingPdfViewer } from '../screens/Admin/SeatingPdfViewer';
import { DutyDashboard } from '../screens/Faculty/DutyDashboard';
import { QrScannerScreen } from '../screens/Faculty/QrScannerScreen';
import { HallTicketScreen } from '../screens/Student/HallTicketScreen';
import { MindMapScreen } from '../screens/Student/MindMapScreen';

const Stack = createNativeStackNavigator();
const Tab = createBottomTabNavigator();

type Props = {
  role: 'admin' | 'faculty' | 'student';
  fullName: string;
  onLogout: () => Promise<void>;
};

const AdminStack = ({ onLogout }: { onLogout: () => Promise<void> }) => (
  <Stack.Navigator>
    <Stack.Screen name="Seating" component={SeatingScreen} options={{ headerRight: () => <Button title="Logout" onPress={onLogout} /> }} />
    <Stack.Screen name="CreateExam" component={CreateExamScreen} />
    <Stack.Screen name="PDFViewer" component={SeatingPdfViewer} />
  </Stack.Navigator>
);

const FacultyStack = ({ onLogout }: { onLogout: () => Promise<void> }) => (
  <Stack.Navigator>
    <Stack.Screen name="DutyDashboard" component={DutyDashboard} options={{ headerRight: () => <Button title="Logout" onPress={onLogout} /> }} />
    <Stack.Screen name="QrScanner" component={QrScannerScreen} />
  </Stack.Navigator>
);

const StudentStack = ({ onLogout }: { onLogout: () => Promise<void> }) => (
  <Stack.Navigator>
    <Stack.Screen name="HallTicket" component={HallTicketScreen} options={{ headerRight: () => <Button title="Logout" onPress={onLogout} /> }} />
    <Stack.Screen name="MindMap" component={MindMapScreen} />
  </Stack.Navigator>
);

const TabShell = ({ role, onLogout }: { role: Props['role']; onLogout: () => Promise<void> }) => (
  <Tab.Navigator>
    <Tab.Screen name="Dashboard" options={{ headerShown: false }}>
      {() => {
        if (role === 'admin') {
          return <AdminStack onLogout={onLogout} />;
        }
        if (role === 'faculty') {
          return <FacultyStack onLogout={onLogout} />;
        }
        return <StudentStack onLogout={onLogout} />;
      }}
    </Tab.Screen>
    {role === 'student' && (
      <Tab.Screen name="Learn" component={MindMapScreen} options={{ title: 'Mind Map' }} />
    )}
  </Tab.Navigator>
);

export const AuthNavigator: React.FC<Props> = ({ role, onLogout }) => {
  return <TabShell role={role} onLogout={onLogout} />;
};
