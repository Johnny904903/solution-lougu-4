# AT_abc438_g [ABC438G] Sum of Min

- 难度：提高+/省选−（difficulty=5）
- 标签：数学, 线段树, 树状数组, 可持久化线段树
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc438_g

## 题目描述

给定整数 $ N, M, K $，一个长度为 $ N $ 的整数序列 $ A=(A_0,A_1,\ldots,A_{N-1}) $，以及一个长度为 $ M $ 的整数序列 $ B=(B_0,B_1,\ldots,B_{M-1}) $。请注意下标从 $ 0 $ 开始。

求 $ \displaystyle\sum_{i=0}^{K-1} \min(A_{i\bmod N}, B_{i \bmod M}) $ 对 $ 998244353 $ 取模的结果。

## 输入格式

输入从标准输入按以下格式给出：

> $ N $   $ M $   $ K $  
> $ A_0 $   $ A_1 $   $ \ldots $   $ A_{N-1} $  
> $ B_0 $   $ B_1 $   $ \ldots $   $ B_{M-1} $

## 输出格式

输出 $ \displaystyle\sum_{i=0}^{K-1} \min(A_{i\bmod N}, B_{i \bmod M}) $ 对 $ 998244353 $ 取模的结果。

## 样例

### 样例输入 #1

```text
3 2 5
3 1 4
1 5
```

### 样例输出 #1

```text
7
```

### 样例输入 #2

```text
4 4 27
6 1 10 42
87 6 21 33
```

### 样例输出 #2

```text
317
```

### 样例输入 #3

```text
5 7 583272014892537201
763832259 547096173 408327452 685495693 212251318
850800766 845647066 240229336 648345577 691868483 740301913 740485849
```

### 样例输出 #3

```text
931208848
```

## 提示

### 样例解释 #1

所求值为 $ \min(3,1)+\min(1,5)+\min(4,1)+\min(3,5)+\min(1,1)=7 $ 。

### 样例解释 #3

注意结果要对 $ 998244353 $ 取模。

### 约束条件

- $ 1\le N,M\le 2\times 10^5 $
- $ 1\le K\le 10^{18} $
- $ 1\le A_i,B_i\le 10^9 $
- 输入的所有值都是整数。

## 题解（共 11 篇，已抓取 11 篇）

### 题解 1：[ABC438G] Sum of Min 题解

- 作者：FFTotoro（UID 556366）
- 发布时间：2026-01-05 13:11
- 点赞：10
- 原文链接：https://www.luogu.com.cn/article/48spgfx1

简单题。枚举 $A_i$ 并考虑能和它一起产生贡献的 $B_j$，这样的 $j$ 必然形如 $(i+KN)\bmod M(K\ge 0)$。

连边 $j\to(j+N)\bmod M$，会形成若干个环，$A_i$ 的贡献就是 $i\bmod M$ 所在的环从 $i\bmod M$ 开始，往后走若干圈，最后再走一小段（具体走多远取决于 $K$）。记这样走形成的序列为 $B_i$，那么 $A_i$ 的贡献即为 $\sum\limits_{j=1}^{|B_i|}\min\{A_i,B_{i,j}\}$。

经典套路，把 $\min$ 拆开，分别计算 $B_{i,j}\le A_i$ 与 $B_{i,j}>A_i$ 的贡献。于是问题转换成了，查询环上一段区间内 $\le A_i$ 的元素之和。这个方法很多，可以离线树状数组做，也可以直接 Merge Sort Tree（多个 $\log$）。赛时手头上正好有[一份板子](https://judge.yosupo.jp/submission/306502)，就选用了后者。

令 $N,M$ 同阶，时间复杂度 $O(N\log N)$ 或 $O(N\log^2 N)$，取决于实现。

放代码：

```cpp
#include<bits/stdc++.h>
using namespace std;
typedef long long ll;
typedef pair<int,int> pii;
typedef pair<int,ll> R;
const int P=998244353;
inline int add(int x,int y){
  int s=x+y; if(s>=P)s-=P; return s;
}
inline void self_add(int &x,int y){
  if((x+=y)>=P)x-=P;
}
struct S{
  vector<ll> v,s;
  S(vector<ll> v={}):v(v),s(v.size()){
    partial_sum(v.begin(),v.end(),s.begin(),plus<ll>());
  }
  R query(int x){
    int p=upper_bound(v.begin(),v.end(),x)-v.begin()-1;
    return make_pair(p+1,~p?s[p]:0);
  }
};
inline S op(S x,S y){
  vector<ll> v(x.v.size()+y.v.size());
  merge(x.v.begin(),x.v.end(),y.v.begin(),y.v.end(),v.begin());
  return v;
}
inline R op(R x,R y){
  return R(x.first+y.first,x.second+y.second);
}
class segtree{
  private:
    int k,m;
    vector<S> w;
    void pushup(int u){
      w[u]=op(w[u<<1],w[u<<1|1]);
    }
  public:
    segtree(vector<S> a){
      int n=a.size();
      k=__lg(n)+(__builtin_popcount(n)>1);
      w.resize((m=1<<k)<<1);
      for(int i=0;i<n;i++)
        w[i+m]=a[i];
      for(int i=m-1;i;i--)
        pushup(i);
    }
    R query(int l,int r,int x){
      if(l>r)return R();
      R c; l+=m,r+=m+1;
      while(l<r){
        if(l&1)c=op(c,w[l++].query(x));
        if(r&1)c=op(w[--r].query(x),c);
        l>>=1,r>>=1;
      }
      return c;
    } // 查询区间 <= x 的元素之和
}; // Merge Sort Tree 模板
int main(){
  ios::sync_with_stdio(false);
  cin.tie(0); cout.tie(0);
  int n,m,w=0; ll k; cin>>n>>m>>k;
  vector<int> a(n),b(m);
  for(auto &i:a)cin>>i;
  for(auto &i:b)cin>>i;
  vector<segtree> T;
  vector id(m,pii(-1,-1));
  vector<int> sz;
  for(int i=0;i<m;i++)
    if(id[i].first<0){
      vector<int> v;
      int s=i;
      do{
        id[s]=make_pair(T.size(),v.size());
        v.emplace_back(s),(s+=n%m)%=m;
      }while(s!=i);
      sz.emplace_back(v.size());
      vector<S> w(v.size());
      for(int i=0;i<v.size();i++)
        w[i]=S(vector<ll>({b[v[i]]}));
      T.emplace_back(w);
    } // 预处理环及环上元素
  for(int i=0;i<n;i++){
    auto [x,y]=id[i%m];
    ll q=k/n+(i<k%n);
    auto qry=[&](int l,int r){
      if(l<=r)return T[x].query(l,r,a[i]);
      R s1=T[x].query(l,sz[x]-1,a[i]),s2=T[x].query(0,r,a[i]);
      return op(s1,s2);
    }; // 环上区间查询，转换到链上做，拆一下询问
    int r=q%sz[x];
    if(r){
      auto [c,s]=qry(y,(y+r-1)%sz[x]);
      self_add(w,(((ll)(r-c)*a[i]+s)%P+P)%P);
    } // 有多出一段单独算
    ll p=q/sz[x];
    auto [c,s]=qry(0,sz[x]-1);
    self_add(w,(((ll)(sz[x]-c)*a[i]+s)%P*(p%P)%P+P)%P); // 整圈的贡献
  }
  cout<<w<<endl;
  return 0;
}
```

---

### 题解 2：AT_abc438_g [ABC438G] Sum of Min 题解

- 作者：Snow_Fairy（UID 902351）
- 发布时间：2026-01-02 18:38
- 点赞：8
- 原文链接：https://www.luogu.com.cn/article/gb7sjvh4

## 解题思路
典。

我们需要求 $\displaystyle\sum_{i=0}^{K-1} \min(A_{i\bmod N}, B_{i \bmod M})$ 的值，容易想到这一定是有一个周期的，那么一定 $N \leq M$（如果不满足，把 $A$ 和 $B$ 交换一下即可），$N = M$ 时就不用多说，相信有实力的各位都会。主要是 $N < M$ 时的情况。

对于这种情况，有实力的各位也都会，因为每一个 $A_i$ 所对应的 $B$ 中的数也是有循环周期的。那么按照顺序，将对于 $1 \leq i \leq N$，满足 $j \bmod M = i$ 的所有 $B_j$ 的第一个周期，全部视为 $A_i$ 所对应的 $B$ 序列。

那么可以对于每一个 $A_i$ 所对应的 $B$ 序列建一棵主席树，用 $B$ 中大于等于 $A_i$ 的个数乘以 $A_i$ 再加上 $B$ 中小于 $A_i$ 的和即可。

---

### 题解 3：ABC438G 题解：记我在禁区内带球奔跑后欢呼雀跃地跑出场地

- 作者：Jasonbenji（UID 1431917）
- 发布时间：2025-12-28 16:45
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/wq8w7whu

# ABC438G 题解：记我在禁区内带球奔跑后欢呼雀跃地跑出场地

## 一、 故事背景（可略过）

Jasonbenji 在打 ABC438 时尝试从后往前切掉 G 题，在做完最后一步转化后坚定地否定了这样能做出 G，然后果断放弃，做完 F 耻辱下播。

赛后读完题解顿时茅厕顿开：我【商标】的都会了，我咋不知道呢？

## 二、 题目做法（正文）

看到原问题，感知一下会发现，$a_i$ 和 $b_j$ 有可能配成一对，当且仅当 $\gcd(n,m)|(i-j)$，于是发现可以按照 $i \bmod\gcd(n,m)$ 将原问题拆成互相类似的 $\gcd(n,m)$ 个小问题，每个小问题与原问题类似，多了 $(n,m)=1$ 的限制。

考虑如何解决小问题 $\operatorname{f}(n,m,a,b,k)$。若能在（亚）线性范围内求解小问题，原问题也能够解决。继续感知问题，可以发现其实配对是以 $\operatorname{lcm}(n,m)$ 为周期的，于是可以把小问题进一步拆分，得：
$$\operatorname{f}(n,m,a,b,k)=\operatorname{f}(n,m,a,b,nm)\cdot\lfloor\frac{k}{nm}\rfloor+\operatorname{f}(n,m,a,b,(k\bmod nm))$$。于是又有了 $k\leq nm$ 的限制，即同一对不会出现多次。

继续考虑如何解决更小问题。为了方便，以下对 $b$ 的下标采用对 $m$ 取模。发现可以对每个 $a_i(0\leq i<n)$ 考虑它参与的配对对答案的贡献。发现与它配对的 $b_j$ 的下标其实是 $i,i+n,i+2n,...$。由于 $n,m$ 互质，根据一些简单的数论知识就知道 $0,n,2n,3n,...,(m-1)n$ 恰好是 $0,1,2,...,m-1$ 的一个排列。~~我都做到这里了但没发现做完了~~。于是上文提到的“$b_j$ 的下标”其实可以视作这个排列的一个区间（可能首位断开），问题变得可做。至于实现，按照 $a_i$ 从小到大的顺序考虑 $i$，双指针同时推动 $j$，用树状数组在排列上维护区间内“有几个 $b_j$ 已经进入”“进入的 $b_j$ 的总和是多少”。然后你惊奇的发现已经得到了 $\operatorname{O}(n\log n)$ 的做法（$\operatorname{O}(m)=\operatorname{O}(n)$）。

## 三、 代码实现

此处先罗列几个容易写错的地方：

1. $m=1$ 可能不好和其他情况融在一起，需要特殊处理；
2. 由于复杂度需要均摊分析，树状数组的大小不能设置为全局的 $m$，而是每个子问题中的小 $m$；
3. 里面有一些很恶心的数论运算，具体参见代码。

```cpp
#include <bits/stdc++.h>

using namespace std;

constexpr int N = 2e5;
constexpr int M = 2e5;
constexpr int P = 998244353;

int n, m, a[N + 1], b[M + 1];
long long k;
int siz, cnt[N + 1];
long long bit[N + 1];

inline void modify(int num, long long by) {
	for (int i = num; i <= siz; i += i & -i) {
		bit[i] += by;
		cnt[i]++;
	}
}

pair<long long, int> query(int num) {
	long long ret = 0;
	int rct = 0;
	for (int i = num; i >= 1; i -= i & -i) {
		ret += bit[i];
		rct += cnt[i];
	}
	return make_pair(ret, rct);
}

pair<long long, int> operator + (pair<long long, int> u, pair<long long, int> v) {
	return make_pair(u.first + v.first, u.second + v.second);
}

pair<long long, int> operator - (pair<long long, int> u, pair<long long, int> v) {
	return make_pair(u.first - v.first, u.second - v.second);
}

int solve_part(int n, int m, vector<int> a, vector<int> b, long long k) {
	if (!k)
		return 0;
	if (m == 1) {
		swap(n, m);
		swap(a, b);
	}
	int step = n % m, now = 0;
	vector<int> ord;
	for (int i = 1; i <= m; i++) {
		ord.push_back(now);
		now = (now + step) % m;
	}
	vector<int> rev(m);
	for (int i = 1; i <= m; i++)
		rev[ord[i - 1]] = i;
	siz = m;
	for (int i = 1; i <= m; i++)
		bit[i] = cnt[i] = 0;
	vector<int> ida(n), idb(m);
	iota(ida.begin(), ida.end(), 0);
	sort(ida.begin(), ida.end(), [&](int u, int v) {
		return a[u] < a[v];
	});
	iota(idb.begin(), idb.end(), 0);
	sort(idb.begin(), idb.end(), [&](int u, int v) {
		return b[u] < b[v];
	});
	int ret = 0;
	auto it = idb.begin();
	for (int i = 0; i < n; i++) {
		int id = ida[i];
		while (it != idb.end() && b[*it] < a[id]) {
			modify(rev[*it], b[*it]);
			it++;
		}
		int fr = id % m, to = (id + step * 1LL * (k / n + (id <= k % n - 1) - 1 + m) % m) % m;
		int l = rev[fr], r = rev[to];
		pair<long long, int> res;
		if (l <= r)
			res = query(r) - query(l - 1);
		else
			res = query(m) - query(l - 1) + query(r);
		ret = ((ret + res.first % P) % P + ((k / n + (id <= k % n - 1)) - res.second) * 1LL * a[id] % P) % P;
	}
	return ret;
}

int solve(int n, int m, vector<int> a, vector<int> b, long long k) {
	int whole = solve_part(n, m, a, b, n * 1LL * m);
	int part = solve_part(n, m, a, b, k % (n * 1LL * m));
	return (whole * 1LL * ((k / (n * 1LL * m)) % P) % P + part) % P;
}

int main() {
	ios::sync_with_stdio(false);
	cin.tie(nullptr);
	cin >> n >> m >> k;
	for (int i = 1; i <= n; i++)
		cin >> a[i];
	for (int i = 1; i <= m; i++)
		cin >> b[i];
	int d = __gcd(n, m), ans = 0;
	for (int i = 1; i <= d; i++) {
		vector<int> va, vb;
		for (int j = i; j <= n; j += d)
			va.push_back(a[j]);
		for (int j = i; j <= m; j += d)
			vb.push_back(b[j]);
		ans = (ans + solve(n / d, m / d, va, vb, k / d + (i <= k % d))) % P;
	}
	cout << ans << '\n';
	return 0;
}
```

---

### 题解 4：又难想又难调。思维链比较长吧。确实我太菜了。

- 作者：litjohn（UID 537934）
- 发布时间：2025-12-28 21:16
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/e21b95x1

题外话：

数竞党的防御性证明会用严谨的逻辑说明结论的正确性，而对“解题思路是如何想到的”一类的问题没有任何启发；oier/acmer 的题解则大多会提示我们从哪里入手，却不加严谨的证明。而本题解采取折中的方案：既对解题思路没有任何启发，也不加严谨的证明。

---

考虑 gcd 的动机在于，对于这样的题，$k$ 巨大。\
于是考虑循环节。发现循环节是 $\mathrm{lcm}(n, m)$。

这时，我们考虑完整的循环节。\
发现在 $n$ 与 $m$ 不互素时这是麻烦的，而 $n$ 与 $m$ 互素时一个循环节内每对 $(a_i, b_j)$ 刚好出现且仅出现一次。

这时考虑 $g = \gcd(n, m)$。\
发现，对于任意 $r$，一个模 $g$ 余 $r$ 的 $i$ 只会和模 $g$ 余 $r$ 的 $j$ 配对。\
这样就能够把非互素情形转化为互素情形。

对于互素情形，循环节是容易处理的。\
考虑多余的一部分。这时，考虑枚举 $i$，寻找能与 $i$ 配对的 $j$。

记 $n' = n / g, m' = m / g$。\
这时，对于一个下标 $i$，能够与它配对的任意 $j$ 与 $kn'+i, k \in \N$ 在模 $m'$ 意义下同余。

这样，我们对 $b$ 重排，将 $b_j$ 挪到 $b_{j \times \mathrm{inv}(n') \bmod m'}$。\
发现所有 $i$ 对应的 $b$ 中元素是一个完整的区间。那么找出这个区间并计算它的贡献。

区间是容易找到的。\
第一个索引是 $i \times \mathrm{inv}(n') \bmod m'$。\
长度则是 $\lfloor c/n' \rfloor + [c \bmod n' \geq i]$。\
其中方括号是艾弗森括号，$c$ 是循环节之外的“剩余部分”的操作总数。

下一步是利用数据结构维护区间的贡献。\
于是转化为给定若干询问 $(\mathrm{range}, \mathrm{lim})$，查询 $\mathrm{range}$ 中小于 $\mathrm{lim}$ 的元素的和与数量。

这是一个二维数点问题。离线使用 BIT 维护值域上前缀计数与前缀和，扫描线即可。

AC 代码：
```cpp
#include <bits/stdc++.h>

using namespace std;
constexpr int mod = 998244353;
int n, m;
long long k;
array<int, 200005> a, b;

pair<long long, long long> exgcd(long long a, long long b) {
    if (b == 0) {
        return {1, 0};
    } else {
        auto [x, y] = exgcd(b, a % b);
        return {y, x - (a / b) * y};
    }
}

struct question {
    int pos, lim;
    bool op;

    question(int pos, bool op, int lim)
        : pos(pos),
          op(op),
          lim(lim) {}

    friend bool operator<(const question &lhs, const question &rhs) {
        return lhs.pos < rhs.pos;
    }
};

int64_t solve(vector<int> &a, vector<int> &b, const int n, const int m, long long cnt) {
    auto copy = b;
    ranges::sort(copy);
    auto prefix_sum = copy;
    for (int i = 0; i + 1 < m; ++i) {
        prefix_sum[i + 1] = (prefix_sum[i + 1] + prefix_sum[i]) % mod;
    }

    long long res = 0;
    const int64_t num = cnt / ((long long) n * m), rem = cnt - num * n * m;
    for (int v: a) {
        auto it = ranges::upper_bound(copy, v);
        int c = distance(copy.begin(), it);

        res = (res + (c > 0 ? prefix_sum[c - 1] : 0) + (long long) (m - c) * v) % mod;
    }
    res = (res * (num % mod)) % mod;
    // cerr << res << "\n";

    const int64_t inv = (exgcd(n, m).first % m + m) % m;
    // cerr << inv << "\n";
    for (int i = 0; i < m; ++i) {
        copy[i * inv % m] = b[i];
    }

    vector<question> questions;
    for (int i = 0; i < n; ++i) {
        const int start = i * inv % m, len = rem / n + (rem % n > i);
        // cerr << i << " " << start << " " << len << "\n";

        if (start + len <= m) {
            questions.emplace_back(start - 1, false, a[i]);
            questions.emplace_back(start + len - 1, true, a[i]);
        } else {
            questions.emplace_back(start - 1, false, a[i]);
            questions.emplace_back(m - 1, true, a[i]);
            questions.emplace_back(len - (m - start) - 1, true, a[i]);
        }
    }

    vector<int> mapping;
    for (int i = 0; i < n; ++i) {
        mapping.push_back(a[i]);
    }

    for (int i = 0; i < m; ++i) {
        mapping.emplace_back(b[i]);
    }

    ranges::sort(mapping);
    mapping.erase(ranges::unique(mapping).begin(), mapping.end());

    vector<int> bit_cnt(mapping.size() + 2, 0), bit_sum(mapping.size() + 2, 0);
    auto get_id = [&mapping](int x) {
        return distance(mapping.begin(), ranges::upper_bound(mapping, x));
    };

    auto low_bit = [](int x) {
        return x & (-x);
    };

    auto query = [low_bit](int pos, auto &arr) {
        int res = 0;
        while (pos) {
            res = (res + arr[pos]) % mod;
            pos -= low_bit(pos);
        }
        return res;
    };

    auto add = [low_bit](int pos, int val, auto &arr) {
        while (pos < arr.size()) {
            arr[pos] = (arr[pos] + val) % mod;
            pos += low_bit(pos);
        }
    };

    sort(questions.begin(), questions.end());
    int ptr = 0;
    for (const auto [pos, lim, op]: questions) {
        if (pos >= 0) {
            // cerr << pos << " " << lim << " " << op << "\n";

            const int f = (op ? 1 : -1);

            while (ptr <= pos) {
                add(get_id(copy[ptr]), 1, bit_cnt);
                add(get_id(copy[ptr]), copy[ptr], bit_sum);
                ptr++;
            }

            const int rank = get_id(lim);
            const int term1 = query(rank, bit_cnt), term2 = query(rank, bit_sum);
            const int64_t term3 = (term2 + (long long) (pos + 1 - term1) * lim) % mod;
            res += f * term3;
            res %= mod;
            if (res < 0) {
                res += mod;
            }
        }
    }
    return res;
}

int main() {
    ios_base::sync_with_stdio(false);
    cin.tie(nullptr);
    cin >> n >> m >> k;
    for (int i = 0; i < n; ++i) {
        cin >> a[i];
    }

    for (int i = 0; i < m; ++i) {
        cin >> b[i];
    }

    const int g = gcd(m, n);
    long long ans = 0;
    for (int i = 0; i < g; ++i) {
        vector<int> tmp1, tmp2;
        for (int j = i; j < n; j += g) {
            tmp1.push_back(a[j]);
        }

        for (int j = i; j < m; j += g) {
            tmp2.push_back(b[j]);
        }

        ans = (ans + solve(tmp1, tmp2, n / g, m / g, k / g + (k % g > i))) % mod;
    }
    cout << ans;
    return 0;
}
```

---

### 题解 5：题解：AT_abc438_g [ABC438G] Sum of Min

- 作者：SkyWave（UID 234992）
- 发布时间：2026-01-06 21:46
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/c5p58pzm

[题目链接](https://www.luogu.com.cn/problem/aT_abc438_g)

比较直接的刻画是：把 $A$ 和 $B$ 分别首尾相连，形成两个环；有两枚棋子 $a, b$，初始时分别在 $A, B$ 的下标 $0$ 上，每个时刻移动一步，一共移动 $K$ 步。

经典结论是，在恰好 $\operatorname{lcm}(N, M)$ 步后，$(a, b)$ 才会首次回到 $(0, 0)$。这对 $N, M \leq 200000$ 来说太过奢侈，需要换一种刻画方式。

---

两枚棋子一起动还是太难观察了。考虑固定 $a$ 在 $x$ 时，找出 $b$ 可能在的所有 $y$。设 $S_x$ 为 $a$ 在 $x$ 时的所有时刻组成的集合，形式化的： $\{ i \in \mathbb{Z} \mid 0\le i<K,\ i \bmod N = x \}$；用 $i$ 来从小到大遍历 $S_x$ 的所有元素，则 $b$ 会依次落在 $i \bmod M$ 上。

因此题目所求，有以下的等价变换：

$$
\sum_{i=0}^{K-1} \min (A_{i \bmod N},B_{i \bmod M})
= \sum_{x=0}^{N-1} \sum_{i \in S_x} \min (A_x, B_{i \bmod M})
$$

从求和式本身考虑，后者只是利用了加法的交换律与结合律，按左式的 $i \bmod N$ 对求和项进行了分组，因此自然成立。接下来只需考虑：对于一个固定的 $x$，如何快速计算 $\sum_{i \in S_x} \min (A_x, B_{i \bmod M})$。

---


若 $x \ge K$，则 $S_x=\varnothing$，对答案无任何贡献；因此下文只讨论 $x<K$ 的情形。

在用 $i$ 以从小到大的顺序遍历 $S_x$ 的所有元素时，$i \bmod M$ 的轨迹可以这样刻画：有一枚棋子 $q$ 初始在 $x \bmod M$，设每次移动前，它所在的下标为 $p$；那么移动后的下标会是 $(p + N) \bmod M$，一共会移动 $|S_x|$，即 $\lceil \frac{K - x}{N} \rceil$ 步。

实际上，$q$ 移动 $\frac{M}{\gcd(N, M)}$ 步会首次回到 $x \bmod M$，也就是说，$q$ 总沿着一个环长为 $\frac{M}{\gcd(N, M)}$ 的简单环移动。

---


先来证明为什么是简单环。根本原因是，
$$
f:\{0,1,\dots,M-1\}\to\{0,1,\dots,M-1\},\quad f(i)=(i+N)\bmod M
$$
是一个双射，即在 $\{0,1,\dots,M-1\}$ 上的一个置换，因此 $q$ 必定在 $x \bmod M$ 所在的一个置换环上移动。

再来证明环长为 $\frac{M}{\gcd(N, M)}$。按照定义，$q$ 在第 $t$ 步会抵达 $(x + tN) \bmod M$，
因此求环长相当于求一个最小的正整数 $t$，满足：
$$
x+tN \equiv x \pmod M \iff tN \equiv 0 \pmod M \iff M \mid tN.
$$
因此最小的满足条件的正整数 $t$，即环长为 $\frac{M}{\gcd(N,M)}$。

证明过程中体现——无论 $x$ 取何值，$t$ 总是 $\frac{M}{\gcd(N,M)}$。因此 $f$ 的每个置换环的环长都会是 $\frac{M}{\gcd(N, M)}$；又因为 $f$ 是在 $\{0,1,\dots,M-1\}$ 上的一个置换，因此共有 $\frac{M}{\frac{M}{\gcd(N, M)}} = \gcd(N, M)$ 个置换环。

以下记环长，即 $\frac{M}{\gcd(N,M)}$ 为 $\text{len}$。

---

下文记 $\text{step}$ 为 $|S_x| + 1$，即  $\lceil \frac{K - x}{N} \rceil + 1$。

有了以上结论的成立，就有了最终刻画：对于一个固定的 $x$，$q$ 会走过 $\left\lfloor \frac{\text{step}}{\text{len}} \right\rfloor$ 次整个置换环，然后从 $x \bmod M$ 出发再走 $\text{step} \bmod \text{len}$ 步（这里的步数包括自身，即走 $0$ 步定义为无动作，走 $1$ 步会到达 $x \bmod M$）。

设 $y$ 遍历了 $q$ 走过的所有下标，那么 $x$ 的贡献是所有的 $\min(A_x, B_y)$ 的和。

走一次完整的置换环的贡献是固定的，因此每次只需统计整环与余下的步数的贡献即可，需要走 $O(\text{len})$ 数量级步。可惜的是，总时间复杂度仍是 $O(NM)$ 级别的，仍需继续优化。

---

为了便于加速统计，先将置换环破环为链。形式化地，对 $x$ 所在的置换环任选一条边并将其断开。若断开后不存在仍保留出边的端点（此时置换环为自环），则无需进一步处理；否则，从断开后仍存在出边的那个端点出发，沿出边依次行走，直到到达另一端点为止。将途中依次经过的下标组成的序列记为 $p$。其中，$p_i$ 表示经过的第 $i$ 个下标（包含起点与终点）。根据定义，$p$ 的长度为 $\text{len}$。

在这一刻画下，沿置换环的访问顺序被完全转化为沿序列 $p$ 的线性访问顺序。因此，对于固定的 $x$，每完整走过一整圈置换环，其贡献恒为：

$$
\sum_{i = 1}^{\text{len}} \min(A_x, B_{p_i})
$$

对于余下的步数的贡献，若其存在，则总是可以拆成 $p$ 上的 $1$ 或 $2$ 个区间，具体的：

记 $k$ 为使得 $p_i = x \bmod M$ 的唯一的 $i$，$r$ 为 $\text{step} \bmod \text{len}$；若 $k + r - 1 \leq \text{len}$，则贡献为：

$$
\sum_{i = k}^{k + r - 1} \min(A_x, B_{p_i})
$$

否则贡献可以拆分为：

$$
\sum_{i = k}^{\text{len}} \min(A_x, B_{p_i}) + \sum_{i = 1}^{k + r - 1 - \text{len}} \min(A_x, B_{p_i})
$$

至此，问题被归约为：对若干区间，快速计算形如 $\sum \min(A_x, B_{p_i})$ 的值。这是一个经典的二维偏序应用，因此整道题可以在 $O((N + M) \log N)$ 的时间复杂度内解决。

---

参考实现：
```cpp
#include <bits/stdc++.h>
using namespace std;

using ll = long long;
using lll = __int128_t;

constexpr int N = 200000 + 1, P = 998244353;

int a[N], as[N], b[N], bel[N], pos[N], tr1[N];
ll tr2[N];
bitset<N> vis;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, m;
    ll k;
    cin >> n >> m >> k;

    for (int i = 0; i < n; ++i) {
        cin >> a[i];
    }
    memcpy(as, a, sizeof(int) * n);
    sort(as, as + n);
    int tota = unique(as, as + n) - as;

    for (int i = 0; i < m; ++i) {
        cin >> b[i];
    }

    int cnt = __gcd(n, m), len = m / cnt;
    vector<vector<int>> cyc(cnt);
    for (int i = 0, idx = 0; i < m; ++i) if (!vis[i]) {
        cyc[idx].reserve(len);
        for (int j = i; !vis[j]; j = (j + n) % m) {
            vis[j] = true;
            bel[j] = idx;
            pos[j] = cyc[idx].size();
            cyc[idx].push_back(b[j]);
        }
        ++idx;
    }

    vector<vector<vector<pair<int, ll>>>> que(cnt, vector<vector<pair<int, ll>>>(len));
    for (int i = 0, up = min<ll>(n, k); i < up; ++i) {
        int x = i % m;
        auto add = [&](int p, ll v) {
            que[bel[x]][p].emplace_back(a[i], v);
        };

        ll step = (k - i - 1) / n + 1, q = step / len;
        int r = step % len;
        add(len - 1, q);
        if (r) {
            if (pos[x] + r - 1 < len) {
                add(pos[x] + r - 1, 1);
                if (pos[x]) {
                    add(pos[x] - 1, -1);
                }
            } else {
                add(len - 1, 1);
                add(pos[x] - 1, -1);
                add(pos[x] + r - 1 - len, 1);
            }
        }
    }

    auto add = [&](int p, int v) {
        for ( ; p <= tota; p += p & -p) {
            ++tr1[p];
            tr2[p] += v;
        }
    };
    auto del = [&](int p, int v) {
        for ( ; p <= tota; p += p & -p) {
            --tr1[p];
            tr2[p] -= v;
        }
    };
    auto sum = [](int p) {
        int cnt = 0;
        ll sum = 0;
        for ( ; p; p &= p - 1) {
            cnt += tr1[p];
            sum += tr2[p];
        }
        return make_pair(cnt, sum);
    };

    auto getrk = [&](int x) {
        return lower_bound(as, as + tota, x) - as + 1;
    };

    lll ans = 0;
    for (int i = 0; i < cnt; ++i) {
        for (int j = 0; j < len; ++j) {
            add(a[j] = getrk(cyc[i][j]), cyc[i][j]);
            for (auto [qv, qx] : que[i][j]) {
                auto [ct, sm] = sum(getrk(qv));
                ans += (lll)qx * (sm + (ll)(j + 1 - ct) * qv);
            }
        }
        for (int j = 0; j < len; ++j) {
            del(a[j], cyc[i][j]);
        }
    }
    cout << (int)(ans % P) << '\n';
    return 0;
}
```

---

### 题解 6：[ABC438G] Sum of Min

- 作者：Genius_Star（UID 979266）
- 发布时间：2025-12-30 09:59
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/zlz0xfsh

宝宝题。

### 思路：

首先钦定 $n \le m$，然后考虑枚举 $i$ 考虑计算每一个 $a_i$ 的贡献，即快速算：

$$\sum_{x = 0}^{k - 1} [x \bmod n = i] \min(a_i, b_{x \bmod m})$$

即这样贡献的 $b$ 一定是 $xn + i$ 形式的：

$$\sum_{x = 0}^{\lfloor \frac{k - 1 - i}{n} \rfloor} \min(a_i, b_{(xn + i) \bmod m})$$

看起来还是不太可做；但是你发现，若建立 $i \to (i + n) \bmod m$ 的边后，整个图构成了若干个独立的环，这是显然的。

于是对于每个 $i$，相当于找在 $i$ 所在这个环上跳 $\lfloor \frac{k - 1 - i}{n} \rfloor$ 次能到的所有点的 $b$ 与 $a_i$ 的 $\min$。

那么考虑对每个环建立主席树，每个 $i$ 的贡献相当于是若干次整环和一个长度 $r < cyclen$ 的散环，即只需要支持求一个数与一个区间内的 $\min$ 的和，主席树维护出现次数和和即可。

时间复杂度为 $O(n \log n)$。

### 完整代码：

```cpp
#include<bits/stdc++.h>
#define lowbit(x) x & (-x)
#define ls(k) k << 1
#define rs(k) k << 1 | 1
#define fi first
#define se second
#define add(x, y) ((x + y >= mod) ? (x + y - mod) : (x + y))
#define dec(x, y) ((x - y < 0) ? (x - y + mod) : (x - y))
#define ctz(x) __builtin_ctz(x)
#define mkp(x, y) make_pair(x, y)
#define popcnt(x) __builtin_popcount(x)
#define open(s1, s2) freopen(s1, "r", stdin), freopen(s2, "w", stdout);
using namespace std;
typedef __int128 __;
typedef long double lb;
typedef double db;
typedef unsigned long long ull;
typedef long long ll;
bool Begin;
const int N = 4e5 + 10, mod = 998244353;
inline ll read(){
	ll x = 0, f = 1;
	char c = getchar();
	while(c < '0' || c > '9'){
		if(c == '-')
			f = -1;
		c = getchar();
	}
	while(c >= '0' && c <= '9'){
		x = (x << 1) + (x << 3) + (c ^ 48);
		c = getchar();
	}
	return x * f;
}
inline void write(ll x){
	if(x < 0){
		putchar('-');
		x = -x;
	}
	if(x > 9)
		write(x / 10);
	putchar(x % 10 + '0');
}
ll k;
int n, ans, m, cnt, vcnt, num;
int a[N], b[N], h[N], id[N], p[N];
vector<int> V[N], rt[N];
struct Node{
	int lson, rson;
	int num;
	ll sum;
}X[N << 5];
inline void pushup(int k){
	X[k].num = X[X[k].lson].num + X[X[k].rson].num;
	X[k].sum = X[X[k].lson].sum + X[X[k].rson].sum;
}
inline void upd(int &k, int l, int r, int i){
	X[++vcnt] = X[k];
	k = vcnt;
	if(l == i && i == r){
		X[k].num += 1;
		X[k].sum += h[i];
		return ;
	}
	int mid = (l + r) >> 1;
	if(i <= mid)
	  upd(X[k].lson, l, mid, i);
	else
	  upd(X[k].rson, mid + 1, r, i);
	pushup(k);
}
inline pair<int, ll> query(int k, int l, int r, int ql, int qr){
	if(!k || ql > qr)
	  return {0, 0ll};
	if(l == ql && qr == r)
	  return {X[k].num, X[k].sum};
	int mid = (l + r) >> 1;
	if(qr <= mid)
	  return query(X[k].lson, l, mid, ql, qr);
	else if(ql > mid)
	  return query(X[k].rson, mid + 1, r, ql, qr);
	else{
		auto L = query(X[k].lson, l, mid, ql, mid), R = query(X[k].rson, mid + 1, r, mid + 1, qr);
		return {L.fi + R.fi, L.se + R.se};
	}
}
inline pair<int, ll> ask(int x, int l, int r, int ql, int qr){
	auto R = query(rt[x][r], 1, cnt, ql, qr);
	auto L = (l ? query(rt[x][l - 1], 1, cnt, ql, qr) : mkp(0, 0ll));
//	cerr << "ask: " << ql << ' ' << qr << ' ' << R.fi << ' ' << L.fi << ' ' << X[rt[x][r]].num << '\n';
	return {R.fi - L.fi, R.se - L.se};
}
inline int get(int x, int l, int r, int v){
	auto X = ask(x, l, r, 1, v), Y = ask(x, l, r, v + 1, cnt);
//	cerr << "get: " << cnt << ' ' << X.se << ' ' << Y.fi << '\n';
	return (1ll * Y.fi * h[v] % mod + X.se) % mod;
}
int main(){
	n = read(), m = read(), k = read() - 1;
	for(int i = 0; i < n; ++i)
	  h[++cnt] = a[i] = read();
	for(int i = 0; i < m; ++i)
	  h[++cnt] = b[i] = read();
	if(n > m){
		swap(n, m);
		swap(a, b);
	}
	for(int i = 0; i < n; ++i){
		int x = i;
		if(id[x])
		  continue;
		int now = ++num, len = 0;
		while(!id[x]){
//			cerr << x << ' ';
			V[num].push_back(x);
			p[x] = len++;
			id[x] = now;
			x = (x + n) % m;
		}
//		cerr << now << '\n';
	}
	sort(h + 1, h + cnt + 1);
	cnt = unique(h + 1, h + cnt + 1) - (h + 1);
//	cerr << "cnt: " << cnt << '\n';
	for(int i = 0; i < n; ++i)
	  a[i] = lower_bound(h + 1, h + cnt + 1, a[i]) - h;
	for(int i = 0; i < m; ++i)
	  b[i] = lower_bound(h + 1, h + cnt + 1, b[i]) - h;
	for(int x = 1; x <= num; ++x){
		for(int i = 0; i < (int)V[x].size(); ++i){
			int now = (i ? rt[x][i - 1] : 0);
//			cerr << V[x][i] << ' ';
			upd(now, 1, cnt, b[V[x][i]]);
			rt[x].push_back(now);
		}
	}
//	cerr << '\n';
	for(int i = 0; i < n; ++i){
		ll qcnt = (k - i) / n + 1;
//		cerr << qcnt << '\n';
		int len = V[id[i]].size();
		ll all = qcnt / len;
		int R = qcnt % len;
//		cerr << all << ' ' << R << '\n';
		int alls = get(id[i], 0, len - 1, a[i]);
//		cerr << alls << '\n';
		ans += 1ll * all % mod * alls % mod;
		ans %= mod;
		if(R){
			int l = p[i], r = min(len - 1, l + R - 1);
//			cerr << l << ' ' << r << '\n';
			ans += get(id[i], l, r, a[i]);
			ans %= mod;
//			cerr << get(id[i], l, r, a[i]) << '\n';
			if(l + R - 1 > len - 1)
				ans += get(id[i], 0, l + R - 1 - (len - 1) - 1, a[i]), ans %= mod;			
		}
//		write(ans);
//		putchar('\n');
//		cerr << i << ' ' <<ans << '\n';
	}
	write(ans);
	return 0;
}
```

---

### 题解 7：AT_abc438_g [ABC438G] Sum of Min题解

- 作者：Phoenix_2010（UID 713914）
- 发布时间：2025-12-28 14:52
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/iqf9npac

注意到对于一个序列 $a$ 来说，走一会就会回到原来的位置，只是面对的 $b$ 的元素不同。这启发我们考虑每个 $a_i$ 的贡献。

考虑 $\sum\limits_{x=0}^{k-1} \min(a_{x\bmod n},b_{x\bmod m})$，当 $x=nq+i(q \in \mathbb{N})$ 时，$a_i$ 产生贡献，此时 $x\bmod m=(nq+i)\bmod m=(q(n\bmod m)+i\bmod m)\bmod m$。

考虑**枚举变量** $q$，发现对于所有 $i\bmod m$，构成了若干个环，总大小为 $m$，我们在其中一个环上跳。$q$ 可能非常大，所以转化为跳了几个完整周期加几步的形式，对两部分分别维护（具体可以看代码）。

套路拆 $\min$，
$$
\sum_{q=0}^{nq+i<k} \min(a_i,b_{(nq+i)\bmod m})=a_i\sum_{q=0}^{nq+i<k}[a_i\le b_{(nq+i)\bmod m}]+ \sum_{q=0}^{nq+i<k} [a_i>b_{(nq+i)\bmod m}]b_{(nq+i)\bmod m}
$$

我们需要维护环上一段区间 $\le a_i$ 的数的个数，以及 $> a_i$ 的数之和。断环成链并用可持久化线段树维护即可。时间复杂度 $O(n\log n)$。
# 代码
```cpp
#include<bits/stdc++.h>
#define mid (l+r>>1)
using namespace std;
typedef long long ll;
const int N=4e5+5,mod=998244353;
struct node{int val,cnt,l,r;}t[20*N];
int n,m,a[N],b[N],c,cnt,x,id[N],pos[N];ll k,ans;vector<int> v,p[N],rt[N];bool vis[N];
inline void lsh()
{
	for(int i=0;i<n;i++) v.push_back(a[i]);for(int i=0;i<m;i++) v.push_back(b[i]);
	sort(v.begin(),v.end());c=unique(v.begin(),v.end())-v.begin();
	for(int i=0;i<n;i++) a[i]=lower_bound(v.begin(),v.begin()+c,a[i])-v.begin()+1;
	for(int i=0;i<m;i++) b[i]=lower_bound(v.begin(),v.begin()+c,b[i])-v.begin()+1;
}
inline void modify(int& p,int lst,int l,int r,int qi)
{
	if(!p) p=++x;t[p].cnt=t[lst].cnt+1;t[p].val=(t[lst].val+v[qi-1])%mod;
	if(l==r) return;
	if(qi<=mid) modify(t[p].l,t[lst].l,l,mid,qi),t[p].r=t[lst].r;
	else modify(t[p].r,t[lst].r,mid+1,r,qi),t[p].l=t[lst].l;
}
inline int query(int p,int l,int r,int ql,int qr,bool f)
{
	if(!p||ql>qr) return 0;
	if(l==ql&&r==qr) return (f?t[p].cnt:t[p].val);
	if(qr<=mid) return query(t[p].l,l,mid,ql,qr,f);
	else if(ql>mid) return query(t[p].r,mid+1,r,ql,qr,f);
	else return (query(t[p].l,l,mid,ql,mid,f)+query(t[p].r,mid+1,r,mid+1,qr,f))%mod;
}
int main()
{
	ios::sync_with_stdio(false);cin.tie(0);cout.tie(0);
	cin>>n>>m>>k;
	for(int i=0;i<n;i++) cin>>a[i];
	for(int i=0;i<m;i++) cin>>b[i];
	lsh();//离散化
    //O(m)预处理出每个环
	for(int i=0;i<m;i++) if(!vis[i])
	{
		cnt++;
		for(int j=i;!vis[j];(j+=n%m)%=m) p[cnt].push_back(j),vis[j]=true,id[j]=cnt,pos[j]=p[cnt].size();//求出在环上的位置
	}
    //对每个环建可持久化线段树
	for(int i=1;i<=cnt;i++)
	{
		rt[i].push_back(0);
		for(auto e:p[i]) rt[i].push_back(0),modify(rt[i][rt[i].size()-1],rt[i][rt[i].size()-2],1,c,b[e]);
		for(auto e:p[i]) rt[i].push_back(0),modify(rt[i][rt[i].size()-1],rt[i][rt[i].size()-2],1,c,b[e]);//断环成链
	}
	for(int i=0;i<n;i++)
	{
		ll q=(k-i-1)/n;
		int ti=i%m,sz=p[id[ti]].size();ll x=q/sz,y=q%sz;//求出跳了x个完整周期，还要跳y步
		(ans+=x%mod*(query(rt[id[ti]][sz],1,c,1,a[i],0)+1ll*v[a[i]-1]*query(rt[id[ti]][sz],1,c,a[i]+1,c,1)%mod))%=mod;//完整周期的答案
		(ans+=query(rt[id[ti]][pos[ti]+y],1,c,1,a[i],0)-query(rt[id[ti]][pos[ti]-1],1,c,1,a[i],0)+mod)%=mod;
		(ans+=1ll*v[a[i]-1]*(query(rt[id[ti]][pos[ti]+y],1,c,a[i]+1,c,1)-query(rt[id[ti]][pos[ti]-1],1,c,a[i]+1,c,1))%mod+mod)%=mod;//再跳y步的答案
	}
	cout<<ans;
	return 0;
}
```

---

### 题解 8：在他脑海中奔跑

- 作者：Loop1st（UID 766517）
- 发布时间：2026-01-01 20:22
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/6ublbd6z

没啥意思的题。

题意其实就是让你求
$$\sum\limits_{i=0}^{n-1}\min(a_i, b_{(pn+i)\bmod m})$$
其中 $pn + i \le k - 1$, 即 $p \in [0, \lfloor\frac{k-i-1}{n}\rfloor] \cap \mathbb{N}$。

我们有结论：连边 $i \rightarrow (i + n) \bmod m$，则会形成 $\gcd(n, m)$ 个等大的环。

证明：考虑 $p=0$，每次 $p \leftarrow (p + n) \bmod m$，不断跳直到重新为 $0$，加的 $x$ 总和就是 $\text{lcm}(n, m)$，有 $\frac{\mathrm{lcm(n,m)}}{n}$ 个点连在一起，$p$ 等于其它同理，所以共有 $\frac{n}{\frac{\text{lcm}(n,m)}{n}} = \gcd(n, m)$ 个连通块。

而上面那个和其实就是让你从 $i$ 开始走，走到一个点 $u$ 则产生 $\min(a_i, b_u)$ 的贡献，一共走 $\lfloor\frac{k-i-1}{n}\rfloor$ 步，同时需要算上 $u = i$。那么显然可以拆成若干圈和一个前缀，主席树维护一下即可。时间复杂度 $\mathcal{O}(n \log n)$。

---

### 题解 9：题解：AT_abc438_g [ABC438G] Sum of Min

- 作者：lw393（UID 1033990）
- 发布时间：2025-12-28 11:46
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/be7klzcu

我们有结论，就是它的循环周期是 $\operatorname{lcm}(n,m)$。但是对于 $\gcd(n,m)$ 很小的时候，我们并不能处理完一整个周期。所以需要进一步思考。

对于 $0\le i< n$，走了 $n$ 步以后，回到了 $i$，但是对应的 $B$ 中的数发生了改变，假设上一次是 $j$，那这一次到达的位置应当是 $(j + n)\bmod m$，就相当于在 $m$ 的环上走了 $n \bmod m$ 步。这个也有循环！所以对于每个数可以处理在这个环上的答案。

那我们如何统计数 $x$ 在环上的答案呢？显然对于走了一个整环的答案是容易处理的，直接求出 $\le x$ 的和与 $> x$ 的数的个数乘上 $x$。现在就是处理非整环问题了。我们可以断环为链，以后就是区间 $\le x$ 的和，区间 $> x$ 的数的个数的问题了，主席树上二分是容易的。

---

### 题解 10：题解：AT_abc438_g [ABC438G] Sum of Min

- 作者：_ayaka_（UID 989571）
- 发布时间：2026-02-02 11:27
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/i2p9slsf

### 思路

首先，可以想到此操作存在循环节，为 $\operatorname{lcm}(N,M)$。然后对于一个循环节，我们发现能和某个数 $A_i$ 配对计算贡献的 $B_i$ 其实也是固定的， 例如 $N=4,M=6$，此时一个循环节中 $A_0$ 会配对一次的 $B_i$ 有 $B_0,B_2,B_4$ 这三者，且 $A_2$ 所要配对的也是这三个。不难发现我们可以把 $A$ 和 $B$ 分成 $\gcd(N,M)$ 组，每一组内的 $A_i$ 和 $B_j$ 都有会互相配对一次。

其次我们来处理每一组对于一个循环节如何求解。可以发现对于 $A_i$ 和 $B_j$，$B_j<A_i$ 的部分是 $B_j$ 提供贡献，$B_j>A_i$ 的部分则是 $A_i$ 提供贡献。那这样我们就可以使用二分来解决这部分问题，枚举没一个 $A_i$，在排序的 $B_j$ 之中找临界点。

但当我们求完了循环节的答案后，仍然可能存在一个余数部分，并且这个余数的级别也是可以到达 $10^{10}$ 的。那这一部分怎么处理呢？

首先依旧对余数部分分组。可以发现在这个余数部分，$A_i$ 会依次配对 $B_{i\bmod M},B_{i+N\bmod M},B_{i+2\times N\bmod M}\dots$，直到某一个 ${i+ x\times N}$ 超出余数。而只要我们让这些配对的 $B$ 连续，就可以相当于 $A_i$ 会与一个区间中的 $B$ 匹配。那我们让 $B_{i\bmod M},B_{i+N\bmod M},B_{i+2\times N\bmod M}$ 构成新数组 $C$，就相当于 $A_i$ 会匹配 $C$ 中一个连续区间，这就把二分转换为了一个二维数点问题，这部分也就解决了。

时间复杂度 $O(n\log n)$。

---

### 题解 11：题解：【ABC438】G - Sum of Min

- 作者：Jason_wzc（UID 1639813）
- 发布时间：2026-01-06 14:35
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/4wcqd2j0

# 题解：【ABC438】G - Sum of Min

题面：[【ABC438】G - Sum of Min](https://atcoder.jp/contests/abc438/tasks/abc438_g)。

## 题目简述

给你整数 $N, M, K$，以及两个整数序列 $A = (A_0, A_1, \dots, A_{N - 1})$，$B = (B_0, B_1, \dots, B_{M - 1})$，下标从 $0$ 开始。

计算 $\displaystyle \sum_{i = 0}^{K - 1} \min(A_{i \bmod N}, B_{i \bmod M})$
并对结果取模 $998244353$。

### 数据范围

- $1 \leq N, M \leq 2 \times 10^5$；

- $1 \leq K \leq 10^{18}$；

- $1 \leq A_i, B_i \leq 10^9$；

- 所有输入均为整数。

## 知识点简述

其实这道题可以采用很多不同的数据结构求解，我用的是树状数组。

### 树状数组

树状数组支持两种操作：**单点修改**和**区间查询**。

- **单点修改**：给定 $x, d$，将 `a[x]` 增加 $d$；

- **区间查询**：给定 $l, r$，求 `a[l...r]` 的和。

比较一下普通数组和树状数组的复杂度：

| 操作| 普通数组 | 树状数组 |
|:-:|:-:|:-:|
| **单点修改** | $O(1)$ | $O(\log n)$ |
| **区间查询** | $O(n)$ | $O(\log n)$ |

具体的原理可以参考[OI-Wiki：树状数组](https://oi.wiki/ds/fenwick)。

## 主要思路

首先，对于本蒟蒻而言，看到题的第一眼想的是先枚举 $\text{lcm}(N, M)$，但是，这个值最大会达到 $4 \times 10^{10}$，显然不可行，怎么办呢？

此时，可以想到，既然 $\text{lcm}(N, M)$ 不可行，为什么不考虑一下 $\gcd(N, M)$ 呢？

因此，令 $G = \gcd(N, M)$，$n = N \div G$，$m = M \div G$，即保证 $n, m$ 互质。

对于每个余数 $r$，只需要考虑那些满足 $i \equiv r \pmod{G}$ 的 $i$（这里的 $i$ 就是题目中的式子中的 $i$）。这时，$i = t \cdot G + r$，其中 $t$ 是一个非负整数。

此时对于原式中的下标来说：

- $i \bmod N = (t \bmod n) \cdot G + r$；

- $i \bmod M = (t \bmod m) \cdot G + r$。

令 $A'_t = A_{r + t \cdot G}$，类似的，可以定义 $B'_t$。那么问题就转化为了对每个 $r$ 独立的计算（这就是代码中 `solve` 函数解决的问题）：

$$
S = \sum_{t = 0}^{b_r - 1} \min\Big(A'_{t \bmod n}, B'_{t \bmod m}\Big)
$$

其中 $b_r$ 是满足 $0 \leq i < K$ 且 $i \equiv r \pmod{G}$ 的 $i$ 的个数。

由于 $n$ 和 $m$ 互质，当 $0 \leq t \leq nm - 1$ 时，$(t \bmod n, t \bmod m)$ 恰好遍历所有可能的组合。

答案即为所有 $S$ 的和。

### 计算独立的 $r$（即计算每个 $S$）

上面就是代码的整体思路了，不过计算独立的 $r$ 具体的实现方法还没有说。具体的，就是以下两点：

- **按值的大小降序处理**：$A'$ 和 $B'$ 中的所有元素从大到小处理，即保证在处理 $v$ 时，所有 $> v$ 的值已经处理过。这样，对于 $v$，如果在对应位置已经被标记，则那个位置的值 $> v$，那么 $t$ 的最小值就是 $v$。

- **位置映射**：由于 $n$ 和 $m$ 互质，对于 $A'$ 的某个位置 $x$，满足 $t \bmod n = x$ 的 $t$，对应的 $B'$ 中的位置是连续的一段。因此可以快速用树状数组的**区间查询操作**计算标记数。

## 代码解析

### 树状数组

先放上模板吧：

```cpp line-numbers
struct tree {
    ll n; // 树状数组的大小
    vector<ll> t; // 树状数组本数组
    inline void init() { // 初始化大小
        t.assign(n + 1, 0);
        return;
    }
    inline void set(ll s, ll x) { // 单点更新操作
        while (s <= n) {
            t[s] += x;
            s += s & (-s); // lowbit(x)
        }
        return;
    }
    inline ll get(ll s) { // 前缀和
        ll res = 0;
        while (s != 0) {
            res += t[s];
            s -= s & (-s);
        }
        return res;
    }
    inline ll get(ll l, ll r) { // 区间查询操作
        return get(r) - get(l - 1);
    }
};
```

### 处理单个 $S$ 的值

如“主要思路”所说，这里给出代码：

```cpp line-numbers
inline mint solve(ll b) {
    // 第一部分：初始化
    t[0].init(), t[1].init();
    vector<tuple<ll, ll, ll>> res;
    // 将所有元素集在一个每个值为 (值, 数组编号, 索引) 的容器里
    for (short d : { 0, 1 }) {
        for (int i = 1; i <= c[d]; i++) {
            res.emplace_back(a[d][i], d, i);
        }
    }
    mint ans = 0;
    sort(res.begin(), res.end(), greater<tuple<ll, ll, ll>>()); // 按值的大小降序处理
    for (auto [v, d, x] : res) {
        ll u = x, r = 0;
        ll len = b / c[d] + (x <= b % c[d]); // 当前元素出现的次数
        t[d].set(p[d][x], 1); // 打上标记
        d ^= 1; // 切换到另外一个数组
        u = p[d][(x - 1) % c[d] + 1]; // 另外一个数组中的起始位置
        if (u + len - 1 <= c[d]) {
            r = t[d].get(u, u + len - 1);
        } else {
            ll tmp = len - (c[d] - u + 1);
            r = t[d].get(u, c[d]) + tmp / c[d] * t[d].get(c[d]) + t[d].get(tmp % c[d]);
        }
        // r 即另一个数组对应位置的值比当前 v 大的次数
        // v 即当前的较小值，见“主要思路”
        ans += mint(r) * v;
    }
    return ans;
}
```

## 时间复杂度

代码写完了，来看一下时间复杂度。

### 数据结构（树状数组）

- 单点更新：$O(\log n)$；

- 区间查询：$O(\log n)$。

### 实际操作

- **单次处理**时，`res` 的长度为 $N + M$，处理 `res[i]` 为 $O(\log N)$，复杂度为 $O((N + M) \log (\min(N, M)))$；

- **处理的次数**为 `gcd` 次。

### 总复杂度

设总的复杂度为 $T$，则：

$$
\begin{align}
T &= gcd × O((n + m) \log gcd) \\
  &= gcd × O((N + M) \div gcd \times \log gcd) \\
  &= O((N + M) \times \log (\max(N, M)))
\end{align}
$$

综上，代码的时间复杂度为 $O((N + M) \log (\max(N, M)))$。

## 完整代码

:::success[Code]
```cpp line-numbers
// Date: 2025-12-27
// Writer: Jason_wzc
#include <iostream>
#include <vector>
#include <algorithm>
#include <tuple>
#include <numeric>
#include <atcoder/all>
#define endl '\n'
using namespace std;
typedef long long ll;
using mint = atcoder::modint998244353;

struct tree {
    ll n;
    vector<ll> t;
    inline void init() {
        t.assign(n + 1, 0);
        return;
    }
    inline void set(ll s, ll x) {
        while (s <= n) {
            t[s] += x;
            s += s & (-s);
        }
        return;
    }
    inline ll get(ll s) {
        ll res = 0;
        while (s != 0) {
            res += t[s];
            s -= s & (-s);
        }
        return res;
    }
    inline ll get(ll l, ll r) {
        return get(r) - get(l - 1);
    }
};
vector<ll> c(2);
vector<tree> t(2);
vector<vector<ll>> a(2), p(2);

inline mint solve(ll b) {
    t[0].init(), t[1].init();
    vector<tuple<ll, ll, ll>> res;
    for (short d : { 0, 1 }) {
        for (int i = 1; i <= c[d]; i++) {
            res.emplace_back(a[d][i], d, i);
        }
    }
    mint ans = 0;
    sort(res.begin(), res.end(), greater<tuple<ll, ll, ll>>());
    for (auto [v, d, x] : res) {
        ll u = x, r = 0;
        ll len = b / c[d] + (x <= b % c[d]);
        t[d].set(p[d][x], 1);
        d ^= 1, u = p[d][(x - 1) % c[d] + 1];
        if (u + len - 1 <= c[d]) {
            r = t[d].get(u, u + len - 1);
        } else {
            ll tmp = len - (c[d] - u + 1);
            r = t[d].get(u, c[d]) + tmp / c[d] * t[d].get(c[d]) + t[d].get(tmp % c[d]);
        }
        ans += mint(r) * v;
    }
    return ans;
}

vector<ll> _c(2); vector<vector<ll>> _a(2);

int main(int argc, char* argv[]) {
    // freopen(".in", "r", stdin);
    // freopen(".out", "w", stdout);
    ios_base::sync_with_stdio(false);
    cin.tie(nullptr); cout.tie(nullptr);

    ll m;
    mint ans = 0;
    cin >> _c[0] >> _c[1] >> m;
    _a[0].resize(_c[0] + 1), _a[1].resize(_c[1] + 1);
    for (short d : { 0, 1 }) {
        for (int i = 1; i <= _c[d]; i++) {
            cin >> _a[d][i];
        }
    }
    ll gcd = __gcd(_c[0], _c[1]);
    t[0].n = c[0] = (_c[0] / gcd);
    t[1].n = c[1] = (_c[1] / gcd);
    a[0].resize(c[0] + 1), a[1].resize(c[1] + 1);
    p[0].resize(c[0] + 1), p[1].resize(c[1] + 1);
    for (short d : { 0, 1 }) {
        for (ll i = 1, j = 1; i <= c[d]; i++) {
            p[d][j] = i, j = (j + c[!d] - 1) % c[d] + 1;
        }
    }
    for (ll k = 1; k <= gcd; k++) {
        for (short d : { 0, 1 }) {
            for (ll i = 1, j = k; i <= c[d]; i++, j += gcd) {
                a[d][i] = _a[d][j];
            }
        }
        ans += solve(m / gcd + (k <= m % gcd));
    }
    cout << ans.val() << endl;
    return 0;
}
```
:::

## 参考资料

本题解在以下**两个方面**参考了资料：

1. “知识点简述”部分，参考[OI-Wiki：：树状数组](https://oi.wiki/ds/fenwick)；

2. “题目简述”部分，参考 Vjudge 由 LLM（gpt-4.1-mini）翻译的[题面](https://vjudge.net/problem/AtCoder-abc438_g#author=GPT_zh)。

## 附录

感谢你看到了这里，不过能不能留下一个点赞、收藏、评论和关注呢？非常感谢。

---

