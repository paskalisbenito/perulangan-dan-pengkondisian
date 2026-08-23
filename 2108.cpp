#include <iostream>
using namespace std;

int main() {
    int nilai = 85;

    switch (nilai / 10) {
     case 10:
     case 9:
        cout << "Nilai A";
        break;
    
    case 8:
        cout << "Nilai B";
        break;

    case 7:
        cout << "Nilai C";
        break;

     default:
        cout << "Nilai D";
    }

    return 0;
}