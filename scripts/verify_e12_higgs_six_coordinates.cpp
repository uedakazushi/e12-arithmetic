// Mod-two ranks in the six-letter cyclic quotient. Compile without NDEBUG.
// The horizontal representative h is a single basis vector repeated twice.
// Forms use a ten-bit mask. The five components of the torus weight are
// packed with powers of 16, with no possible alias in any equality tested.
#include <algorithm>
#include <array>
#include <cassert>
#include <functional>
#include <iostream>
#include <map>
#include <queue>
#include <set>
#include <string>
#include <unordered_map>
#include <vector>
#ifdef NDEBUG
#error This certificate requires assertions.
#endif

using namespace std;
using ll = long long;
using word = array<int, 6>;
const int e = 10, f = 11, h = 12;
int stage(int x) { return x == e ? 2 : x == f ? 0 : 1; }
inline int weight(int x) {
  return x >= 10 ? 0 : ((x & 1) ? -1 : 1) * (1 << (4 * (x / 2)));
}
int fw(int A) {
  int v = 0;
  for (int i = 0; i < 10; i++)
    if (A >> i & 1)
      v += weight(i);
  return v;
}
ll code(word w, int A) {
  int best = 0;
  for (int i = 1; i < 6; i++)
    for (int j = 0; j < 6; j++) {
      int a = w[(i + j) % 6], b = w[(best + j) % 6];
      if (a != b) {
        if (a < b)
          best = i;
        break;
      }
    }
  ll k = A;
  for (int i = 0; i < 6; i++)
    k = k * 16 + w[(best + i) % 6];
  return k;
}
struct Mat {
  unordered_map<ll, int> rid;
  vector<set<int>> rows, cols;

  int row(ll k) {
    auto [it, b] = rid.emplace(k, rows.size());
    if (b)
      rows.emplace_back();
    return it->second;
  }
  void add(ll k, int j) {
    int i = row(k);
    if (!cols[j].erase(i))
      cols[j].insert(i);
  }
  int col() {
    cols.emplace_back();
    return cols.size() - 1;
  }
  // Eliminate only differential columns in the first pass.
  // A candidate column is updated whenever it meets the pivot row.
  // The second pass uses the least remaining entry as a pivot.
  void reduce(int base, array<int, 3> expected) {
    for (int j = 0; j < (int)cols.size(); j++)
      for (int i : cols[j])
        rows[i].insert(j);
    priority_queue<pair<int, int>> q;
    auto push = [&](int i) {
      if (rows[i].size())
        q.push({-int(rows[i].size()), i});
    };
    for (int i = 0; i < (int)rows.size(); i++)
      push(i);
    int r = 0;

    while (!q.empty()) {
      auto [n, i] = q.top();
      q.pop();
      if (-n != (int)rows[i].size())
        continue;
      int p = -1;
      for (int j : rows[i])
        if (j < base && (p < 0 || cols[j].size() < cols[p].size()))
          p = j;
      if (p < 0)
        continue;
      r++;

      vector<int> b(rows[i].begin(), rows[i].end());
      for (int j : b)
        if (j != p) {
          for (int a : cols[p]) {
            if (cols[j].erase(a))
              rows[a].erase(j);
            else {
              rows[a].insert(j);
              cols[j].insert(a);
            }
          }
        }
      for (int a : cols[p]) {
        rows[a].erase(p);
        push(a);
      }
      cols[p].clear();
    }
    int s = 0;
    map<int, int> cp;
    assert(base == expected[0] && r == expected[1]);
    assert(int(cols.size()) - base == expected[2]);
    for (int j = 0; j < base; j++)
      assert(cols[j].empty());
    cout << "n=" << base << " r=" << r << " added=" << expected[2] << endl;
    for (int j = base; j < (int)cols.size(); j++) {

      while (!cols[j].empty()) {
        int i = *cols[j].begin();
        if (!cp.count(i)) {
          cp[i] = j;
          s++;
          break;
        }
        int p = cp[i];
        for (int a : cols[p]) {
          if (cols[j].erase(a))
            rows[a].erase(j);
          else {
            rows[a].insert(j);
            cols[j].insert(a);
          }
        }
      }
    }
    assert(s == expected[2]);
  }
};
// The full tensor with no horizontal letter or the periodic pattern
// V V h V V h. Only the source words of stage seven are needed.
void run(int v, bool hor, array<int, 3> expected) {
  Mat M;
  map<int, vector<int>> F;
  for (int a = 0; a < 1024; a++)
    if (__builtin_popcount(a) == 3)
      F[fw(a) + v].push_back(a);
  word w;
  function<void(int, int, int)> rec = [&](int i, int t, int x) {
    if (i < 6) {
      for (int j = 0; j < 12; j++) {
        w[i] = j;
        rec(i + 1, t + stage(j), x + weight(j));
      }
      return;
    }
    if (t != 7 || !F.count(x))
      return;
    if (!hor)
      for (int a = 1; a < 6; a++)
        for (int j = 0; j < 6; j++) {
          if (w[(j + a) % 6] != w[j]) {
            if (w[(j + a) % 6] < w[j])
              return;
            break;
          }
        }
    if (hor && w[0] > w[3])
      return;
    if (hor && w[0] == w[3] && w[1] > w[4])
      return;
    // de = sum theta_c w_c, d(w_{c xor 1}) = theta_c f.
    for (int a : F[x]) {
      int j = M.col();
      for (int b = 0; b < 6; b++)
        for (int c = 0; c < 10; c++) {
          if (a >> c & 1)
            continue;
          if (w[b] != e && w[b] != (c ^ 1))
            continue;
          word u = w;
          u[b] = w[b] == e ? c : f;
          M.add(code(u, a | (1 << c)), j);
        }
    }
  };
  if (!hor)
    rec(0, 0, 0);
  else {
    for (int x = 0; x < 12; x++)
      for (int y = 0; y < 12; y++) {
        w[0] = x;
        w[1] = y;
        w[2] = h;
        w[5] = h;
        for (int b = 0; b < 12; b++)
          for (int c = 0; c < 12; c++) {
            w[3] = b;
            w[4] = c;
            rec(6, stage(x) + stage(y) + stage(b) + stage(c) + 2,
                weight(x) + weight(y) + weight(b) + weight(c));
          }
      }
  }
  // Append the test columns. First take all two-forms in D_eef.
  // Then take every four-form with either efw or few, without imposing
  // the geometric isotropic restriction on any of the test columns.
  int base = M.cols.size();
  auto mask = [](int a, int b) { return (1 << a) | (1 << b); };
  for (int A = 0; A < 1024; A++)
    if (__builtin_popcount(A) == 2) {
      if (!hor && -fw(A) == v) {
        int j = M.col();
        for (int i = 0; i < 10; i++)
          for (int k = 0; k < i; k++)
            if (!(A & mask(i, k)))
              for (int x = 0; x < 2; x++)
                for (int y = 0; y < 2; y++) {
                  word u = {e, e, f, e, e, f};
                  u[x] = k;
                  u[3 + y] = i;
                  M.add(code(u, A | mask(i, k)), j);
                }
      }
    }
  for (int x = hor ? h : 0; x < (hor ? h + 1 : 10); x++)
    for (int o = 0; o < 2; o++) {
      word u = {e, f, x, e, f, x};
      if (o)
        swap(u[0], u[1]), swap(u[3], u[4]);
      for (int a = 0; a < 1024; a++)
        if (__builtin_popcount(a) == 4 && 2 * weight(x) - fw(a) == v) {
          int j = M.col();
          M.add(code(u, a), j);
        }
    }
  cout << "weight " << v << " " << hor << endl;
  M.reduce(base, expected);
}
// The relation is ab + ba + X, where X is the formal two-letter
// inverse tensor on all remaining planes. A non-core cyclic word
// has a distinguished separator X here.
int project(string w) {
  if (w.find('X') == string::npos) {
    string c = w;
    for (size_t i = 1; i < w.size(); i++)
      c = min(c, w.substr(i) + w.substr(0, i));
    return c == "aababb" || c == "ababab";
  }
  size_t i = w.find('X');
  w = w.substr(i) + w.substr(0, i);
  size_t j = w.find("ab");
  if (j == string::npos)
    return w == "Xbbaa" || w == "XXX";
  string x = w, y = w;
  return project(x.replace(j, 2, "ba")) ^ project(y.replace(j, 2, "X"));
}

void check_core() {
  string w = "aabb";
  do {
    assert((project(w + "ab") ^ project(w + "ba") ^ project(w + "X")) == 0);
  } while (next_permutation(w.begin(), w.end()));
}

int main() {
  check_core();
  run(0x1111, true, {648, 612, 2});
  run(0x11, true, {1536, 1398, 6});
  run(0, true, {3360, 2979, 20});
  run(0x1113, false, {2060, 1940, 2});
  run(0x11112, false, {6560, 6140, 2});
  run(0x1111, false, {25760, 23140, 8});
  run(0x13, false, {4690, 4255, 6});
  run(0x112, false, {14035, 12673, 6});
  run(0x2, false, {28100, 24696, 20});
  run(0x11, false, {50000, 43746, 13});
  run(0, false, {93200, 79809, 5});
  cout << "all rank increments verified" << endl;
}
