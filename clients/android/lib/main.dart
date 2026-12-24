// Placeholder entry point for the future Caromputer Android client.
// Product screens, API clients, and authentication are intentionally absent.
import 'package:flutter/widgets.dart';

void main() {
  runApp(const CaromputerPlaceholder());
}

class CaromputerPlaceholder extends StatelessWidget {
  const CaromputerPlaceholder({super.key});

  @override
  Widget build(BuildContext context) {
    return const Directionality(
      textDirection: TextDirection.ltr,
      child: Center(
        child: Text('Caromputer: Android client skeleton'),
      ),
    );
  }
}
