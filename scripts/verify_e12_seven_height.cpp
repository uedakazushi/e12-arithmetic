// c++ -O3 -std=c++17 verify_e12_seven_height.cpp -o /tmp/check-e12-seven
// Exact six height coefficients for
// F=z^2-y^3-x^7+(1+x^2+4x^4)y+4x^3 over F_7.
// Lift the coefficients 1,4 to the integers 1,4. The coefficient of
// (wxyz)^k in F^k equals that in (-F)^k since k=7^s-1 is even.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>

using std::array;
using std::vector;
using Int = std::int64_t;
constexpr int pw[] = {1,7,49,343,2401,16807,117649};

// Multiplicities in the order y, x^2y, x^4y, x^3, x^7, y^3.
// z^2 occurs k/2 times, whose base-7 digits are all 3.
struct Step {
    array<int,6> digit;
    int x, y; // carries for x and y exponents
};
struct Options { bool ready = false; vector<Step> steps; };
Options memo[18][7][6][6];

const vector<Step>& choices(int cx, int cy, int carry, int next) {
    assert(cx <= 17 && cy <= 6 && carry <= 5 && next <= 5);
    auto &slot = memo[cx][cy][carry][next];
    if (slot.ready) return slot.steps;
    slot.ready = true;
    const int total = 3 + 7*next - carry;
    for (int a=0; a<=6; ++a) for (int b=0; b<=6; ++b)
    for (int c=0; c<=6; ++c) for (int d=0; d<=6; ++d) {
        const int x = cx + 2*b + 4*c + 3*d;
        if (x%7 != 6) continue;
        for (int f=0; f<=6; ++f) {
            const int e = total-a-b-c-d-f;
            if (e<0 || e>6) continue;
            const int y = cy + a+b+c + 3*f;
            if (y%7 == 6) slot.steps.push_back({{a,b,c,d,e,f}, x/7+e, y/7});
        }
    }
    return slot.steps;
}

struct Check {
    int s, q, k;
    vector<int> val, inv, power4;
    int numerator;
    Int count = 0, sum = 0;

    explicit Check(int exponent) : s(exponent), q(pw[s]), k(q-1),
                                 val(q), inv(q), power4(q) {
        int unit = 1;
        inv[0] = power4[0] = 1;
        for (int i=1; i<=k; ++i) {
            int j=i;
            val[i]=val[i-1];
            while (j%7 == 0) { j/=7; ++val[i]; }
            unit = Int(unit)*j%q;
            power4[i] = power4[i-1]*4%q;
            // Inverse of the unit part of i! by Euler's theorem.
            Int v=1, t=unit;
            for (int n=q-q/7-1; n; n/=2) {
                if (n%2) v=v*t%q;
                t=t*t%q;
            }
            assert(v*unit%q==1);
            inv[i]=int(v);
        }
        numerator=Int(unit)*inv[k/2]%q;
    }

    void visit(int level, int cx, int cy, int carry, int valuation,
               const array<int,6>& index) {
        if (level==s) {
            assert(cx==0 && cy==0 && carry==0);
            auto [a,b,c,d,e,f]=index;
            assert(a+b+c+d+e+f==k/2 && 2*b+4*c+3*d+7*e==k && a+b+c+3*f==k);
            int v=val[k]-val[k/2];
            Int term=numerator;
            for (int i : index) { v-=val[i]; term=term*inv[i]%q; }
            assert(v==valuation);
            term=(term*pw[v]%q)*power4[c+d]%q;
            sum += ((e+f)%2) ? -term : term;
            ++count;
            return;
        }
        // By Legendre, the multinomial valuation is the sum of carries.
        int last = (level+1==s) ? 0 : s-1-valuation;
        for (int next=0; next<=last; ++next) {
            for (const auto& step : choices(cx,cy,carry,next)) {
                if (level+1==s && (step.x || step.y)) continue;
                auto row=index;
                for (int i=0;i<6;++i) row[i]+=pw[level]*step.digit[i];
                visit(level+1,step.x,step.y,next,valuation+next,row);
            }
        }
    }
};

int main() {
    for (int s=1; s<=6; ++s) {
        Check test(s);
        test.visit(0,0,0,0,0,{});
        std::cout<<"s="<<s<<" terms="<<test.count<<" residue="<<test.sum%test.q<<"\n";
        assert(test.sum%test.q == 0);
    }
}
