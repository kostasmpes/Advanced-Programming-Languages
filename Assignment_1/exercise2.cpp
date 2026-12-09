
//ΚΩΝΣΤΑΝΤΙΝΟΣ ΜΑΥΡΟΔΗΣ (3212016107)

#include<iostream>
using namespace std;

template <typename T> // βαζουμε οποιαδηποτε τυπο δεδομενου θελουμε με το template
class Samos
{
public:
    Samos(T  x[],int n) //συναρτηση που παιρνει σαν ορισμα εναν πινακα και το μεγεθος του
    {
        cout <<  " einai oi energiakoi epithewrites tou karlovasou"<< endl;
        int sum =0;
        int avarage =0;
        for ( int i=0; i<n; i++) // υπολογισμοσ μο για καρλοβασι
        {

            sum = sum + x[i];
            avarage = sum / n;
        }

        cout << "o mesos oros gia karlovasi einai :"<< "" << avarage << endl;

    }

} ;

template<>
class Samos<char>
{
public:
    Samos(char x[],int n) //δευτερη κλαση παιρνει ορισματα εναν πινακα χαρακτηρων και μεγεθος πινακα
    {

        cout << "einai oi energiakoi epithewrites tou batheos"<<endl;
        int sum=0;
        int avarage1=0;


            for(int j=0; j<n; j++) // υπολογισμοσ μο για το βαθυ
            {
                sum+=x[j];
                avarage1=sum/n;
            }
            cout <<"o mesos oros gia bathi einai :"<< "" << avarage1 << endl;


    }

};

template<>
class Samos<double>
{
public:
    Samos(double pinaka[],int n)
    {

        cout << "einai oi energiakoi epithewrites tou pithagoriou"<<endl;
        double sum=0;
        double avarage2=0;


            for(int j=0; j<n; j++) // μο για πυθαγορειο
            {
                sum+=pinaka[j];
                avarage2=sum/n;
            }
            cout <<"o mesos oros gia pithagorio einai :"<< "" << avarage2 << endl;

    }

};
double mo (int avarage,int avaraga1,double avarage2) // συναρτηση η οποια υπολογιζει τον μο της σαμου
{
   double k = avarage+avaraga1+avarage2;
   return (k/15);
}




int main ()
{

    int temp[5] = {5,2,1,4,5};
    Samos<int>Karlovasi(temp,5);//Μέσω της κλάσης Samos δημιουργούμε το αντικείμενο Καρλόβασι τυπου INT και περνάμε μέσω του constructor τον πίνακα temp
    char array[5] = {'D','B','A','D','C'};
    array[0]=4; array[1]=2; array[2]=1; array[3]=4; array[4]=3;
    Samos<char>bathi(array,5);//Μέσω της κλάσης Samos δημιουργούμε το αντικείμενο βαθυ τυπου CHAR και περνάμε μέσω του constructor τον πίνακα array
    double pinaka[5] = {2.3,5,1.7,4.9,3.3};
    Samos<double>pithagorio(pinaka,5);//Μέσω της κλάσης ΕΑ δημιουργούμε το αντικείμενο Καρλόβασι τυπου DOUBLE και περνάμε μέσω του constructor τον πίνακα pinaka
cout<<mo(3,2,3.44)<<""<<": einai o mesos oros ths samou"<<endl;
}
