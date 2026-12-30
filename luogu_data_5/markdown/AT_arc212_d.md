# AT_arc212_d [ARC212D] Two Rooms

- 难度：提高+/省选−（difficulty=5）
- 标签：爬山算法 Local search
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc212_d

## 题目描述

有 $N$ 个人，编号为 $1,2,\ldots,N$。对于 $i \neq j$，第 $i$ 个人和第 $j$ 个人之间的亲密度为 $A_{i,j}$。

现在要给每个人分配房间（房间 $X$ 或房间 $Y$）。每个人将前往被分配到的房间。允许其中一间房间为空。

若第 $i$ 个人满足以下条件，则称第 $i$ 个人处于**良好状态**：

> （与第 $i$ 个人分在同一房间的所有人的亲密度之和）$\geq$（与第 $i$ 个人分在不同房间的所有人的亲密度之和）。

请输出一种分配方案，使得所有 $N$ 个人都处于良好状态。

可以证明，总存在一种满足条件的分配方案。

## 输入格式

输入由标准输入给出，格式如下：

> $N$  
> $A_{1,1}\ A_{1,2}\ \cdots\ A_{1,N}$  
> $A_{2,1}\ A_{2,2}\ \cdots\ A_{2,N}$  
> $\vdots$  
> $A_{N,1}\ A_{N,2}\ \cdots\ A_{N,N}$

## 输出格式

输出一种满足条件的分配方案。如果有多种答案，可以输出其中任意一种。用一个长度为 $N$ 的字符串 $S$ 表示分配方案，若第 $i$ 个人被分配到房间 $X$，则 $S$ 的第 $i$ 位为 `X`；若被分配到房间 $Y$，则为 `Y`。

## 样例

### 样例输入 #1

```text
4
0 4 -2 -1
4 0 -3 -5
-2 -3 0 2
-1 -5 2 0
```

### 样例输出 #1

```text
XXYY
```

### 样例输入 #2

```text
3
0 0 0
0 0 0
0 0 0
```

### 样例输出 #2

```text
XXX
```

## 提示

### 样例解释 1

假设第 $1,2$ 个人分到房间 $X$，第 $3,4$ 个人分到房间 $Y$。

对于第 $1$ 个人，与其分到同一房间的是第 $2$ 个人，亲密度之和为 $4$，与其分在不同房间的是第 $3,4$ 个人，亲密度之和为 $(-2)+(-1)=-3$，因此满足良好状态。

其余所有人也都处于良好状态，因此这个分配方案成立。

输出 `YYXX` 也是可以的。

### 样例解释 2

允许有房间为空。

### 数据范围

- $2 \leq N \leq 50$
- $-50 \leq A_{i,j} \leq 50$
- $A_{i,j} = A_{j,i}$
- $A_{i,i}=0$
- 所有输入值均为整数。

由 ChatGPT 5 翻译

## 题解（共 11 篇，已抓取 11 篇）

### 题解 1：题解：AT_arc212_d [ARC212D] Two Rooms

- 作者：_SLIDE_（UID 1045961）
- 发布时间：2026-02-28 20:10
- 点赞：9
- 原文链接：https://www.luogu.com.cn/article/ogjcxppy

为了方便，先把题目中**良好状态**的定义转化为：
> 与第 $i$ 个人分在同一房间的所有人的亲密度之和 $-$ 与第 $i$ 个人分在不同房间的所有人的亲密度之和 $\geq 0$。

设该值为 $sum_i$，房间为 $typ_i$（为 $0$ 或 $1$）。

考虑一种暴力：先随便钦定每一个人的房间，一旦存在 $sum_i<0$，就将第 $i$ 个人换一个房间。又因为 $a_{i,j}$ 对 $sum_j$ 为 $\pm a_{i,j}$，则
$$
sum_i\larr -sum_i\\
\forall typ_i=typ_j,sum_j\larr sum_j-2a_{i,j}\\
\forall typ_i\ne typ_j,sum_j\larr sum_j+2a_{i,j}\\
typ_i\larr 1-typ_i
$$
然后一直搞到不存在 $sum_i<0$ 为止。

大佬 [Louis_lxy](https://www.luogu.com.cn/user/1203411) 将这种做法的复杂度证明为 $\mathcal O(n^3V)$ 及以内，其中 $V$ 为值域。
:::info[证明]{open}
注意到一个恒成立的不等式：$-nV\le -\sum a_{i,j}\le sum_i\le\sum a_{i,j}\le nV$。

于是 $-n^2V\le\sum sum_i\le n^2V$。

每一次需要修改，意味着存在 $sum_i<0$，它修改一次就会令 $sum_i\larr -sum_i$，也就是令 $\sum sum_i$ 加上一个不低于 $2$ 的数。

也就是说，总的修改次数 $\mathcal O(n^2V)$，每一次修改 $\mathcal O(n)$，所以总复杂度在 $\mathcal O(n^3V)$ 及以内。
:::

:::success[AC 代码]{open}
```cpp
#include <bits/stdc++.h>
#define fi first
#define se second
#define mid ((l+r)>>1)
#define bmid ((l+r+1)>>1)
#define pb push_back
#define eb emplace_back
using namespace std;
using ll= long long;
#ifndef ONLINE_JUDGE
template <typename tp>
void _debug(const tp& t) {cerr<<t<<'\n';}
template <typename tp,typename... args>
void _debug(const tp& t, const args&... rest) {cerr<<t<<' ';_debug(rest...);}
#define debug(...) _debug(#__VA_ARGS__ " =", __VA_ARGS__)
#else
#define debug(...) 0
#endif
const int N=55,H=N<<2,inf=1000000000,mod=1000000007;
int n,typ[N],su[N],a[N][N];
void rev(int id) {
	for(int i=1;i<=n;i++) {
		if(typ[i]==typ[id]) su[i]-=a[id][i]<<1;
		else su[i]+=a[id][i]<<1;
	}
	su[id]*=-1;
	typ[id]^=1;
}
int main() {
	cin.tie(nullptr)->sync_with_stdio(false);
	srand(time(0));
	cin>>n;
	for(int i=1;i<=n;i++) {
		for(int j=1;j<=n;j++)
			cin>>a[i][j],su[i]+=a[i][j];
	}
	while(1) {
		bool flg=1;
		for(int i=1;i<=n;i++) {
			if(su[i]<0)
				rev(i),flg=0;
		}
		if(flg) {
			for(int j=1;j<=n;j++)
				cout<<char('X'+typ[j]);
			return 0;
		}
	}
	return 0;
}
```
:::

---

### 题解 2：ARC212D 解题报告

- 作者：Bolaris0717（UID 359113）
- 发布时间：2026-03-21 20:10
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/e7n3whuc

不是构造的构造题。

没有什么很好的组合结构，限制很松散，考虑一下调整法。

单次调整的操作就是选取一个元素，更换其所在组。

考虑找一个咕值：对于一种分组方式，定义其估价为处于良好状态的人的数目。

那么我们只需通过若干次操作让估价变大，当估价达到 $n$ 时，就找到了一组解。

注意在调整过程中这个估价不一定会单调递增，所以需要用模拟退火实现调整的过程。甚至不需要调参。

```cpp
constexpr db T0 = 200, Tk = 0.01, Delta = 0.9985;

void Solve() {
    int n; cin >> n;
    vector<vector<int>> a(n, vector<int>(n));
    for (auto &f : a) for (int &x : f) cin >> x;

    do {
        vector<int> id(n), sum(n);
        for (int i = 0; i < n; ++i) {
            id[i] = rand(0, 2);
        }
        for (int i = 0; i < n; ++i) {
            for (int j = 0; j < n; ++j) {
                sum[i] -= a[i][j];
                if (id[i] == id[j]) {
                    sum[i] += 2 * a[i][j];
                }
            }
        }
        for (db T = T0; T > Tk; T *= Delta) {
            for (int test = 7; test--; ) {
                int p = rand(0, n);
                auto sum_ = sum;
                sum_[p] = 0;
                for (int i = 0; i < n; ++i) if (i != p) {
                    if (id[i] == id[p]) {
                        sum_[p] -= a[p][i];
                        sum_[i] -= 2 * a[i][p];
                    }
                    else {
                        sum_[p] += a[p][i];
                        sum_[i] += 2 * a[i][p];
                    }
                }
                id[p] ^= 1; // id -> id_
                int mn = count_if(begin(sum), end(sum), [&](int x) {
                    return x >= 0;
                });
                int mn_ = count_if(begin(sum_), end(sum_), [&](int x) {
                    return x >= 0;
                });
                if (mn_ >= mn) {
                    sum = sum_;
                    if (mn_ == n) {
                        for (int x : id) cout << (x ? 'X' : 'Y');
                        clog << 1e3 * clock() / CLOCKS_PER_SEC << "ms\n";
                        return;
                    }
                } else {
                    if (rand(0., 1.) > exp((mn_ - mn) / T)) { // drawback
                        id[p] ^= 1;
                    } else { // receive
                        sum = sum_;
                    }
                }
            }
        }
    } while (1);
}
```

奇怪的是另一种咕值方式似乎过不了，不太懂。

另一种咕值方式：对于一种分组方式，定义其估价为 $W = \min_i f(i)$，其中 $f(i)$ 表示与 $i$ 在同组的亲密度减去与 $i$ 在不同组的亲密度。

那么我们只需通过若干次操作让 $W$ 变大，只要 $W$ 非负，就找到了一组解。

---

### 题解 3：题解：AT_arc212_d [ARC212D] Two Rooms

- 作者：thy21171（UID 794067）
- 发布时间：2026-01-15 09:37
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/m7vcwcjc

为什么都会爬山算法啊……（本蒟蒻不会）

于是我使用更暴力的算法——**模拟退火！**

每次随机选一个人调整到另外一个队伍，动态维护当前合法的人数，当所有人都合法时，直接输出。

Code：

[Link](https://atcoder.jp/contests/arc212/submissions/72432403)

```cpp
#include <bits/stdc++.h>
typedef long long ll;
const int N = 51;

std::mt19937_64 rd(std::chrono::steady_clock::now().time_since_epoch().count());
int g(int a, int b) { return rd() % (b - a + 1) + a; }

int n, a[N][N], b[N], v[N], sum;

#define T0 1e6
#define eps 1e-2

void update(int pos) {
	b[pos] ^= 1;
	v[pos] = 0;
	for (int i = 1; i <= n; ++i) v[pos] += b[i] == b[pos] ? a[i][pos] : -a[i][pos];
	for (int i = 1; i <= n; ++i)
		if (i ^ pos)
			if (b[i] == b[pos]) v[i] += a[i][pos] << 1;
			else v[i] -= a[i][pos] << 1;
	sum = 0;
	for (int i = 1; i <= n; ++i) sum += v[i] >= 0;
}

void simulateAnneal() {
    for (double T = T0; T >= eps; T *= 1 - eps) {
        ll tmp = sum;
        int p = g(1, n);
		update(p);
		if (sum == n) { for (int i = 1; i <= n; ++i) putchar(b[i] ? 'Y' : 'X'); exit(0); }
        if (sum > tmp) continue;
        else 
            if (exp(double(sum - tmp) / T) * UINT64_MAX >= rd()) continue;
            else update(p);
    }
}

int main() 
{
    scanf("%d", &n);
    for (int i = 1; i <= n; ++i)
		for (int j = 1; j <= n; ++j) 
			scanf("%d", &a[i][j]);
	for (int i = 1; i <= n; ++i) {
		b[i] = 0;
		for (int j = 1; j <= n; ++j)
			v[j] += a[i][j];
	}
	for (int i = 1; i <= n; ++i) sum += v[i] >= 0;
    double start = clock();
    while (1) simulateAnneal();
    // printf("%lld\n", sum);
    return 0;
}
```

题外话：赛时不知道调参的重要性，T 了两个点，掉大分了/哭。

---

### 题解 4：还是随机化好想

- 作者：A6n6d6y6（UID 750329）
- 发布时间：2026-01-15 16:38
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/dq3sfx4j

## 闲话

被 C 的阴间式子恶心到了，D 题看后瞬秒。

## 题意

[传送门](https://www.luogu.com.cn/problem/AT_arc212_d)

有 $n$ 个人，编号为 $1\sim n$，$i$ 和 $j$ 之间的亲密度为 $a_{i,j}$（不妨认为 $a_{i,i}=0$）。

有两个房间 $X$ 和 $Y$，构造一种让每个人进入**其中一个**房间的方案，要求：对于**每个人**，**与同一个房间中所有人的亲密度之和**大于等于**与另一个房间中所有人的亲密度之和**。

## 思路

### 一些约定

令 $V=\max a_i$ 表示值域。

### 题意转化

设 $t_i\in\{-1,+1\}$，若 $t_i$ 为 $+1$ 表示 $i$ 在房间 $X$，否则若 $t_i$ 为 $-1$ 表示 $i$ 在房间 $Y$。

题目要求即为：

$$
\forall i\in[1,n],(\sum_{j=1}^n[t_i=t_j]a_{i,j})-(\sum_{j=1}^n[t_i\neq t_j]a_{i,j})\ge0
$$

充分利用所 $t_i$ 的性质，可以得到：

$$
\forall i\in[1,n],\sum_{j=1}^nt_it_ja_{i,j}\ge0
$$

现在所求即为**构造** $t_i$，使得所有 $h(i)=\sum_{j=1}\limits^nt_it_ja_{i,j}$ 大于等于 $0$。

### 构造方案

直接构造十分困难，不妨考虑从所有 $t_i=+1$ 的情况进行**调整**。

随便找到一个不合法的人即他的 $h(i)<0$，考虑直接把他分配到另一个房间去，即取反 $t_i$ 并更新 $h(i)$，**反复执行此操作**，直到所有人的 $h(i)\ge 0$。

正确性显然，考虑时间复杂度。

令 $H=\sum\limits_{i=1}^n h(i)$，调整一个**不合法**的人 $i$ 时，有 $h(i)\lt 0$，调整后：

对于 $i$ 来说，对 $H$ 的贡献会**从负的变成正的**。

对于**其他人**来说，把 $i$ 的贡献系数**取反**，对 $H$ 影响的值就是 $-h(i)$，而 $-h(i)$ 显然是**正的**。

所以每次调整操作会让 $H$ **增加**，而 $H_{\max}$ 的量级是 $O(n^2V)$。

**到达** $H_{\max}$ 后，此时**不存在调整方法**，那么就意味着此时**必然合法**（不然就存在调整的方法了）。

由于每次调整**只会修改** $O(n)$ 的 $a_{i,j}$ 系数，所以**单次调整**不难做到 $O(n)$ 而不是 $O(n^2)$。

所以**总时间复杂度**为 $O(n^3V)$。

## 代码

当时打的时候是**随机**找的一个 $h(i)\lt 0$ 的人，口胡了一个复杂度，不过这其实对复杂度没有什么影响。

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int maxn=1e2+10;
int a[maxn][maxn],t[maxn],w[maxn],p[maxn];
mt19937 maker(random_device{}());
signed main(){
	ios::sync_with_stdio(false);
	cin.tie(0);cout.tie(0);
	int n;cin>>n;
	for(int i=1;i<=n;i++)
		for(int j=1;j<=n;j++)
			cin>>a[i][j];
	for(int i=1;i<=n;i++)t[i]=+1;
	for(int i=1;i<=n;i++)
		for(int j=1;j<=n;j++)
			w[i]+=t[i]*t[j]*a[i][j];
	for(int i=1;i<=n;i++)p[i]=i;
	while(true){
		bool flag=0;
		shuffle(p+1,p+n+1,maker);
		for(int o=1;o<=n;o++){
			int i=p[o];
			if(w[i]>=0)continue;
			flag=1;
			for(int j=1;j<=n;j++)
				w[i]-=t[i]*t[j]*a[i][j];
			for(int j=1;j<=n;j++)
				w[j]-=t[i]*t[j]*a[j][i];
			t[i]=-t[i];
			for(int j=1;j<=n;j++)
				w[i]+=t[i]*t[j]*a[i][j];
			for(int j=1;j<=n;j++)
				w[j]+=t[i]*t[j]*a[j][i];
		}
		if(!flag)break;
	}
	for(int i=1;i<=n;i++)
		cout<<(~t[i]?"X":"Y");
	return 0;
}
```

---

### 题解 5：题解：AT_arc212_d [ARC212D] Two Rooms

- 作者：WaterM（UID 943083）
- 发布时间：2026-01-13 19:31
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/44s7v5x9

初始设置所有人的 $ans[i]=\text X$。然后不断循环，每次找到一个不满足题意的人，就 flip $ans[i]$。都满足就输出，结束。

下证正确性。  
定义势能函数 $f=\sum_{i,j\in \text X}a_{i,j}+\sum_{i,j\in \text Y}a_{i,j}$。
我们断言，$f$ 达到最大值的时候就会有一组解。
> 考虑反证：若有一个人不满足条件，我就给这个人移到相反房间去。那么因为他不满足条件，所以【同一房间的 $a$ 之和】小于【不同房间的 $a$ 之和】，相同变不同，不同变相同，$f$ 会变大，矛盾。

关于复杂度：我们通过这样的调整，每调整一次至少会使得 $f$ 增加 $1$。而这个 $f$ 是有上界 $O(n^2\max a)$ 的。所以总复杂度 $O(\text{poly } n\max a)$。取决于调整的复杂度。

---

### 题解 6：AT_arc212_d [ARC212D] Two Rooms

- 作者：_Arlecchino__（UID 1228834）
- 发布时间：2026-01-12 15:43
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/9ihdfl4m

## AT\_arc212\_d \[ARC212D] Two Rooms

暴力出奇迹。

### 题面：

给定 $n$ 个人和两两之间的好感度，将他们分配至两个房间，使得每个人与同一房间内其余人的好感度之和大于等于此人与另一房间内所有人的好感度之和，求一种方案。

### 思路：

人数很少，最多只有 $50$，然后就有一个大胆的想法：

刚开始把所有人扔在左边；

每一次枚举所有人，判断是否有不合法的人，若有就将其移动到另一房间，否则直接输出方案。

本质上就是贪心，非常粗暴，时间复杂度未知。

但是：

我们钦定 $S$ 为所有人的总亲密值（同房间减异房间）。上述找到的不合法的人，也就是对 $S$ 贡献为负的人；将其放入另一房间就使其贡献变为正了。

换句话说，在上述操作中，$S$ 是严格单调递增的。

又注意到，$S$ 的值域会非常小，在一万左右，也就是最多进行一万次操作，每次操作 $O(n)$ 枚举 $O(n)$ 修改，总的时间复杂度不到千万，轻松通过。

### 代码：

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
int n,a[55][55];
bool ans[55];
signed main(){
    ios::sync_with_stdio(0);
    cin.tie(0);cout.tie(0);
    cin>>n;
    for(int i=1;i<=n;i++){
        for(int j=1;j<=n;j++){
            cin>>a[i][j];
        }
    }
    while(true){
        bool flag=false;
        for(int i=1;i<=n;i++){
            int sum=0;
            for(int j=1;j<=n;j++)sum+=a[i][j];
            if(sum>=0)continue;
            for(int j=1;j<=n;j++){
                a[i][j]*=-1;
                a[j][i]*=-1;
            }
            ans[i]=!ans[i];
            flag=true;
            break;
        }
        if(flag==false)break;
    }
    for(int i=1;i<=n;i++){
        if(ans[i]==false)cout<<"X";
        else cout<<"Y";
    }
    return 0;
}
```

---

### 题解 7：题解：AT_arc212_d [ARC212D] Two Rooms

- 作者：EricWan（UID 377873）
- 发布时间：2026-01-13 13:16
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/rtaf5f75

定义一个人的房间 $c_i\in\{0,1\}$，定义感受 $k(i,c)=\sum\limits_{j=1}^na_{i,j}[c_i=c_j]-\sum\limits_{j=1}^na_{i,j}[c_i\neq c_j]$，定义当前的价值为 $f(c)=\sum\limits_{i=1}^nk(i,c)$。

爬山法，先把人任意分配到房间。维护每个人的感受。

重复执行，每次挑选一个感受是负的人，将他的 $c$ 翻转，更新全部 $k(i,c)$。直到每个人的感受都是非负的，输出 $c$。

---

复杂度证明：

我们发现，翻转一个人后 $f$ 缩小说明有人从合法变成了不合法，反之同理。所以对于任何一个 $f$ 的峰值，我们就有一个答案。

若当前状态不合法，则会翻转一个人，容易发现翻转后的 $f$ 会增加，$-n^2V\le f\le n^2V$，所以总翻转次数最大是 $n^2V$，经过这么多次对 $f$ 的增加，总能达到一个 $f$ 的峰值。最终复杂度是合理的。

---

### 题解 8：题解：AT_arc212_d [ARC212D] Two Rooms

- 作者：Louis_1346（UID 515836）
- 发布时间：2026-01-22 20:42
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/4fu9re0j

新奇的思路，不愧是给 ARC 投的题目。

其他题解证明部分都没怎么说清楚，有的连条件都没说完，这里重新说一遍。

我们令 $f_i$ 表示一个人计算出来的好感值，我们考虑对于 $f_i<0$ 人将其调换群体，同时我们所有人的好感度之和为 $p$，那么显然每一次调换都会使得 $p$ 增加。

解法是一直做这个调换直到做不了了为止，那么就需要证明再不能调换的时候一定不会出现小于 $0$ 的情况，即可以一直调换。

考虑反证法，首先对于一个 $f_i<0$ 的位置，一定存在一种方法调整，由于不会出现全部大于 $0$ 的方案，于是一定有位置 $f_i<0$，所以可以一直调整，但是 $p$ 显然根据不同数据有不同的上限，与之前的结论矛盾，综上，一定存在调整后的方案使得没有 $<0$ 的位置。

考虑复杂度，调整最多 $O(n^2V)$ 次，每一次计算贡献 $O(n^2)$，那么可以做到 $O(n^5)$ 的复杂度。

---

### 题解 9：题解：AT_arc212_d [ARC212D] Two Rooms

- 作者：mahaorui2012（UID 923953）
- 发布时间：2026-01-18 14:35
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/v6ihdepi

想法很清奇啊。没见过。

# 思路

令 $F_i=\sum a_ia_j(-1)^{[room_i\neq room_j]},G=\sum F_i$，则把一个 $F_i<0$ 的人的 $room_i$ 翻转必将使 $G\leftarrow G-4F_i$ 严格变大，而 $G$ 上界是 $O(\sum A_{ij})=O(n^2V)$，调整一次复杂度 $O(n)$，因此 $O(n^2V^2)$ 复杂度即可达到 $G$ 的一个峰值。

显然 $G$ 取峰值是一组解，因为此时 $\forall i,F_i\geq 0$，即满足要求。

# AC CODE

```cpp
#include <iostream>
using namespace std;

const int N=55;

int arr[N][N],F[N];
bool room[N];

int main(){
	ios::sync_with_stdio(false);
	cin.tie(0);cout.tie(0);

	int n;
	cin>>n;
	for(int i=1;i<=n;++i){
		for(int j=1;j<=n;++j){
			cin>>arr[i][j];
			F[i]+=arr[i][j];
		}
	}
	while(true){
		int x=-1;
		for(int i=1;i<=n;++i){
			if(F[i]<0){
				x=i;
				break;
			}
		}if(x==-1) break;
		room[x]^=1;
		F[x]=0;
		for(int i=1;i<=n;++i){
			F[x]+=(room[x]==room[i]?1:-1)*arr[x][i];
		}for(int i=1;i<=n;++i){
			F[i]+=2*(room[x]==room[i]?1:-1)*arr[x][i];
		}
	}
	for(int i=1;i<=n;++i){
		cout<<(room[i]?'X':'Y');
	}
	return 0;
}
```

---

### 题解 10：题解：AT_arc212_d [ARC212D] Two Rooms

- 作者：Frostveil（UID 1420917）
- 发布时间：2026-01-16 15:46
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/y16lczna

这道题怎么这么神奇啊，思路好想，但是主要的困难是证明其正确性。

## 思路
因为题目 $N \le 50$ ，所以我们考虑乱搞，每次都只取第一个人的值 $val_i \lt 0$ 的，然后把他交换到另一边去，这样就可以保证这个人的值 $val_i  \gt 0$ 了。~~这样你就能在蒙圈的过程中过了。~~

## 证明
假设我们更改了 $i$ 位置上的值。那么其前后面的有些值会变得不满足要求。

分类讨论一下：

如果是前面的值变得不满足要求，那么我们下次就从它出发，最多往后 $n$ 次，就可以让不满足的位置不再变小了。（因为下标都成 $1$ 了）。

如果是后面的值变得不满足要求，那么太好了！我们的任务又向前推进了一步！这样就更容易满足了。

时间复杂度应该是 $O(n^3)$ 吧。

## code
```
#include<bits/stdc++.h>
#define int long long
using namespace std;
char *p1,*p2,buf[1<<20],out_buf[1<<20],*p_out=out_buf;
#define nc() (p1==p2 && (p2=(p1=buf)+fread(buf,1,100000,stdin),p1==p2)?EOF:*p1++)
inline int read(){int x=0,f=1;char ch=nc();while(ch<48||ch>57){if(ch=='-'){f=-1;}ch=nc();}while(ch>=48&&ch<=57){x=(x<<3)+(x<<1)+(ch^48);ch=nc();}return x*f;}
inline void read_str(string&s){s.clear();char ch=nc();while(ch==' '||ch=='\n'){ch=nc();}while(ch!=' '&&ch!='\n'&&ch!=EOF){s.push_back(ch);ch=nc();}}
inline void write(int x){if(x<0){*p_out++='-';x=-x;}if(x>9){write(x/10);}*p_out++=x%10+'0';}
inline void putch(char c){*p_out++=c;}
inline void flush_out(){fwrite(out_buf,1,p_out-out_buf,stdout);p_out=out_buf;}
const int N=55;
int n,a[N][N],s[N]; 
bool fl[N];
signed main(){
	n=read();
	for(int i=1;i<=n;i++){
		for(int j=1;j<=n;j++){
			a[i][j]=read();
			s[i]+=a[i][j];
		}
	}
	while(1){
		bool can=1;
		for(int i=1;i<=n;i++){
			if(s[i]<0){
				s[i]=-s[i];
				fl[i]^=1;
				for(int j=1;j<=n;j++){
					if(fl[i]==fl[j]){
						s[j]+=2*a[i][j];
					}
					else{
						s[j]-=2*a[i][j];
					}
				}
				can=0;
				break;
			} 
		}
		if(can){
			break;
		}
	}
	for(int i=1;i<=n;i++){
		if(fl[i]==1){
			putch('Y');
		}
		else{
			putch('X');
		}
	}
	flush_out();
}
```
## 后言
为啥我在考场上只想到了随机化啊。

---

### 题解 11：题解：AT_arc212_d [ARC212D] Two Rooms

- 作者：cyq32ent（UID 435347）
- 发布时间：2026-01-13 20:43
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/55ss3ubr

场上不会做，于是先尝试搞一个启发式的爬山算法，试图找规律，然后意外的过了。

首先把所有人都关在 X 房间中。然后反复扫描 $1$ 到 $N$，遇到不满意的人就把他关到另一个房间里，直到所有人都满意。具体的，设 $x_i$ 为 $1$，当 $i$ 在 X 房间中，否则 $x_i=-1$，设 $s_i=\sum_{j=1}^N[i\neq j]A_{i,j}x_j$，那么把 $i$ 关到另一个房间里相当于 $s_j\leftarrow s_j-2A_{j,i}x_i$，$x_i\leftarrow -x_i$；第 $i$ 个人是满意的，当 $s_ix_i\geq 0$。

```cpp
#include<bits/stdc++.h>
using namespace std;
int N,A[100][100],x[100],s[100];
int main(){
	cin>>N;for(int i=0;i<N;i++)for(int j=0;j<N;j++)cin>>A[i][j];
	for(int i=0;i<N;i++)x[i]=1;
	for(int i=0;i<N;i++)for(int j=0;j<N;j++)if(i!=j)s[i]+=A[i][j];
	while(1){
		int f=0;
		for(int i=0;i<N;i++)if(x[i]*s[i]<0){
			f=1,x[i]=-x[i];
			for(int j=0;j<N;j++)if(j!=i)s[j]+=2*A[j][i]*x[i];
			break;
		}if(!f)break;
	}for(int i=0;i<N;i++)if(x[i]==1)cout<<'X';else cout<<'Y';
	return 0;
}
```

---

