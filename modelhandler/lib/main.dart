import 'package:flutter/material.dart';
import 'package:modelhandler/screen/chat_screen.dart';
import 'package:modelhandler/screen/dashboard_screen.dart';
import 'package:modelhandler/screen/login_screen.dart';
import 'package:modelhandler/screen/product_screen.dart';
import 'package:modelhandler/screen/signup_screen.dart';
import 'package:modelhandler/screen/student_screen.dart';
import 'package:supabase_flutter/supabase_flutter.dart';


void main() async {
  WidgetsFlutterBinding.ensureInitialized();
  await Supabase.initialize(url: 'https://mojmfldofdobovwsfnmr.supabase.co', 
  anonKey: 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6Im1vam1mbGRvZmRvYm92d3Nmbm1yIiwicm9sZSI6ImFub24iLCJpYXQiOjE3NzE4NjkyOTUsImV4cCI6MjA4NzQ0NTI5NX0.v17BxKiKYRB9MvTfMEOUTtTG7iaVFX16UdNqloslLMM');
  runApp(const MyApp());
}

class MyApp extends StatelessWidget {
  const MyApp({super.key});

  // This widget is the root of your application.
  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: 'Flutter Demo',
      theme: ThemeData(

        colorScheme: .fromSeed(seedColor: Colors.deepPurple),
      ),
      home: const ChatPage(username: 'User'),
    );
  }
}
