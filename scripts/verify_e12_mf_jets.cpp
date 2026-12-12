// Matrix jets over F_729. Compile with c++ -O3 -std=c++17.
// Pass the executable path to verify_e12_mf_jets.py; codes are 0,...,728.
#ifdef NDEBUG
#error "Build without -DNDEBUG so the verification runs."
#endif
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>

using std::array;
using std::vector;
using std::cout;
using std::cin;
using F = std::uint16_t;
using Vec = vector<F>;
constexpr int q = 729, n = 22;
F plusF[q][q], timesF[q][q], negF[q], invF[q];

// Multiplication is reduced by 1+t+...+t^6 at t a primitive seventh root.
void init_field() {
    for (int i = 0; i < q; ++i) for (int j = 0; j < q; ++j) {
        int d[7] = {}, p = 1;
        int a = i;
        for (int h = 0; h < 6; ++h, a /= 3) {
            int b = j;
            for (int l = 0; l < 6; ++l, b /= 3) {
                d[(h+l)%7] += (a%3)*(b%3);
                if (h == l) plusF[i][j] += p*((a%3+b%3)%3);
            }
            p *= 3;
        }
        for (int h = 5; h >= 0; --h)
            timesF[i][j] = 3*timesF[i][j]+(d[h]-d[6]+30)%3;
        if (timesF[i][j] == 1) invF[i] = j;
    }
    for (int i = 0; i < q; ++i) {
        negF[i] = timesF[2][i];
        assert(!plusF[i][negF[i]] && (!i || invF[i]));
    }
}

struct Index {
    int w, r, c, x, y;
    auto order() const { return array<int,5>{-w, r, c, x, y}; }
};
struct Space {
    vector<Index> term;
    int locate[n][n][12][6]{};
    Space(const array<int,n>& u, int shift) {
        for (int r = 0; r < n; ++r) for (int c = 0; c < n; ++c) {
            int h = shift + u[c] - u[r];
            for (int y = 0; 14*y <= h; ++y)
            for (int x = 0; 14*y+6*x <= h; ++x) {
                assert(x < 12 && y < 6);
                term.push_back({h-14*y-6*x,r,c,x,y});
            }
        }
        std::sort(term.begin(), term.end(),
                  [](Index a, Index b){return a.order() < b.order();});
        for (int i = 0; i < size(); ++i) {
            auto [w,r,c,x,y] = term[i];
            locate[r][c][x][y] = i+1;
        }
    }
    int id(int r, int c, int x, int y) const {
        int i = locate[r][c][x][y] - 1;
        assert(i >= 0);
        return i;
    }
    int size() const { return int(term.size()); }
    Vec scalar(int x, int y) const {
        Vec a(size());
        for (int i = 0; i < n; ++i) a[id(i,i,x,y)] = 1;
        return a;
    }
};

struct Pair { F in, out; };
struct Product {
    vector<vector<Pair>> rows;
    Product(const Space& a, const Space& b): rows(a.size()) {
        for (int i = 0; i < a.size(); ++i) {
            auto l = a.term[i];
            for (int j = 0; j < a.size(); ++j) {
                auto r = a.term[j];
                if (l.c == r.r)
                    rows[i].push_back({F(j), F(b.id(l.r,r.c,l.x+r.x,l.y+r.y))});
            }
        }
    }
    void apply(Vec& out, const Vec& left, const Vec& right) const {
        for (int i = 0; i < int(rows.size()); ++i) if (left[i]) {
            auto mul = timesF[left[i]];
            for (auto [j,l] : rows[i]) if (right[j])
                out[l] = plusF[out[l]][mul[right[j]]];
        }
    }
};

struct Pivot {
    int column = -1;
    F scale;
    vector<Pair> tail, prior;
};
struct Reduction {
    const Space& in;
    const Space& out;
    const Product& product;
    const Vec& T;
    vector<Pivot> pivots;
    vector<int> order;
    Reduction(const Space& a, const Space& b, const Product& p, const Vec& t):
        in(a), out(b), product(p), T(t), pivots(b.size()) {
        Vec x(a.size());
        for (int i = 0; i < a.size(); ++i) {
            x[i] = 1;
            Vec r(b.size());
            product.apply(r, x, T);
            product.apply(r, T, x);
            insert(r, i);
            x[i] = 0;
        }
        assert(order.size() == 2592);
        auto norm = b.scalar(1,2);
        int rank = order.size();
        insert(norm, a.size());
        assert(int(order.size()) == rank+1);
    }

    void insert(Vec& v, int col) {
        vector<Pair> prior;
        for (int j = 0; j < out.size(); ++j) if (v[j]) {
            auto& a = pivots[j];
            if (a.column < 0) {
                a.column = col;
                a.scale = invF[v[j]];
                a.prior.swap(prior);
                auto m = timesF[a.scale];
                for (int i = j+1; i < out.size(); ++i)
                    if (v[i]) a.tail.push_back({F(i),m[v[i]]});
                order.push_back(j);
                return;
            }
            prior.push_back({F(j),v[j]});
            auto m = timesF[negF[v[j]]];
            for (auto [i,c] : a.tail) v[i] = plusF[v[i]][m[c]];
        }
    }

    // Given r, write r = TX+XT + c x y^2 w^8 I.
    F solve(const Vec& r, Vec& x) const {
        Vec v = r;
        for (int j = 0; j < out.size(); ++j) if (v[j]) {
            const auto& a = pivots[j];
            assert(a.column >= 0);
            auto m = timesF[negF[v[j]]];
            for (auto [i,c] : a.tail) v[i] = plusF[v[i]][m[c]];
        }
        F coord = 0;
        for (auto it = order.rbegin(); it != order.rend(); ++it) {
            const auto& a = pivots[*it];
            F t = timesF[a.scale][v[*it]];
            if (a.column == in.size()) coord = t;
            else x[a.column] = t;
            if (t) {
                auto m = timesF[negF[t]];
                for (auto [j,c] : a.prior) v[j] = plusF[v[j]][m[c]];
            }
        }
        Vec test(out.size());
        product.apply(test, x, T);
        product.apply(test, T, x);
        for (int i = 0; i < n; ++i) {
            auto j = out.id(i,i,1,2);
            test[j] = plusF[test[j]][coord];
        }
        assert(test == r);
        return coord;
    }
};
using Direction = array<int,2>;
constexpr Direction directions[] = {{3,0},{4,0},{5,0},{1,1},{2,1},
                                     {3,1},{4,1},{0,2},{1,2},{2,2}};
// Coordinates of each obstruction are normalized by xy^2 (index 8).
// Arc 10 is x^5+y^2, arc 11 is x^5+x^2y, and arc 12 is
// t(x^4y+y^2)-t^2 xy^2. The other ten arcs are linear.
constexpr int expected_orders[13] = {0,0,28,11,5,13,2,28,1,1,2,4,10};
constexpr int labels[] = {1,2,3,4,5,8};
constexpr F expected[6][6] = {
    {229,1,5,142,677,448}, {125,1,21,572,503,629},
    {72,1,234,12,162,26}, {631,1,19,359,395,498},
    {556,1,445,204,503,166}, {383,1,373,151,379,608}
};
void run(int row) {
    int label = 0;
    cin >> label;
    assert(cin && label == labels[row]);
    array<int,n> u;
    for (auto& x : u) {
        cin >> x;
        assert(cin && -1 <= x && x <= 22);
    }
    Space odd(u,21), even(u,42);
    assert(odd.size()==3256 && even.size()==8338);
    Product product(odd,even);
    int nnz;
    cin >> nnz;
    assert(cin && nnz > 0 && nnz <= odd.size());
    Vec T(odd.size());
    for (int i = 0; i < nnz; ++i) {
        int r,c,w,x,y,v;
        cin >> r >> c >> w >> x >> y >> v;
        assert(cin && 0<=r && r<n && 0<=c && c<n && 0<=x && x<12 &&
               0<=y && y<6 && 0<v && v<q);
        int j = odd.id(r,c,x,y);
        assert(odd.term[j].w == w && !T[j]);
        T[j] = v;
    }
    Vec square(even.size());
    product.apply(square,T,T);
    for (int i=0;i<n;++i) {
        square[even.id(i,i,0,3)] = plusF[2][square[even.id(i,i,0,3)]];
        square[even.id(i,i,0,1)] = plusF[1][square[even.id(i,i,0,1)]];
        square[even.id(i,i,7,0)] = plusF[2][square[even.id(i,i,7,0)]];
    }
    assert(square == Vec(even.size()));
    Reduction r(odd,even,product,T);
    cout << "delta" << label;
    for (int arc=0; arc<13; ++arc) {
        vector<Vec> X(29,Vec(odd.size()));
        int k;
        F result=0;
        for (k = 1; k <= 28; ++k) {
            Vec b(even.size());
            auto add_term = [&](int index, F coefficient) {
                auto [i,j] = directions[index];
                for (int h=0; h<n; ++h) {
                    int v = even.id(h,h,i,j);
                    b[v] = plusF[b[v]][coefficient];
                }
            };
            if (k==1) {
                if (arc<10) add_term(arc,1);
                else {
                    add_term(arc==12 ? 6 : 2, 1);
                    add_term(arc==11 ? 4 : 7, 1);
                }
            }
            if (k==2 && arc==12) add_term(8,2);
            for (int h=1;h<k;++h) product.apply(b, X[h], X[k-h]);
            F c = r.solve(b, X[k]);
            if (c) {
                result=c;
                cout << " " << k << ":" << c;
                break;
            }
            for (auto& a: X[k]) a=negF[a];
        }
        if (k>28) cout << " >28";
        assert(expected_orders[arc] == (k>28 ? 0 : k));
        auto a = expected[row];
        const F coords[] = {0,0,a[5],negF[a[4]],a[3],negF[a[4]],1,
                            a[5],1,a[0],a[2],a[3],a[4]};
        assert(result == coords[arc]);
    }
    cout << std::endl;
}
int main() {
    init_field();
    for (int i=0; i<6; ++i) run(i);
}
