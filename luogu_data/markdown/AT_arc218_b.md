# AT_arc218_b [ARC218B] All Minus

- 难度：提高+/省选−（difficulty=4）
- 标签：博弈论
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc218_b

## 题目描述

黑板上写着 $N$ 个非负整数 $A_1, A_2, \dots, A_N$。

Alice 和 Bob 进行一场游戏。从 Alice 开始，两人轮流执行以下操作，将黑板上的整数全部清空（变为 0 个）的一方获胜。

- 设当前黑板上写着的最小非负整数为 $m$。
    - 当 $m > 0$ 时，选择一个满足 $1 \le x \le m$ 的正整数 $x$。将黑板上所有整数分别减去 $x$ 后的数值进行重写。
    - 当 $m = 0$ 时，从黑板上写着的 $0$ 中，删除至少一个。

请判断当双方都采取最优策略以求获胜时，获胜者是哪一方。

题目给出了 $T$ 个测试用例，请分别求解。

## 输入格式

输入通过标准输入给出，格式如下：

> $T$\
> $\mathrm{case}_1$\
> $\mathrm{case}_2$\
> $\vdots$\
> $\mathrm{case}_T$

各测试用例的格式如下：

> $N$\
> $A_1$ $A_2$ $\dots$ $A_N$

## 输出格式

输出 $T$ 行。第 $i$ 行针对 $\mathrm{case}_i$，如果 Alice 获胜则输出 `Alice`，如果 Bob 获胜则输出 `Bob`。

## 样例

### 样例输入 #1

```text
5
1
2
3
1 1 1
4
1 2 3 4
7
3 1 4 1 5 9 2
3
218 503 2026
```

### 样例输出 #1

```text
Alice
Bob
Bob
Bob
Alice
```

## 提示

**样例解释 1**

对于第 $1$ 个测试用例，可能的游戏进程如下：

- 初始时，黑板上写着 $2$。
- Alice 选择 $x = 1$。黑板上写着 $1$。
- Bob 选择 $x = 1$。黑板上写着 $0$。
- Alice 选择并删除 $1$ 个 $0$。黑板上什么也没有了。

当双方都采取最优策略时，获胜者是 Alice。

对于第 $2$ 个测试用例，可能的游戏进程如下：

- 初始时，黑板上写着 $1, 1, 1$。
- Alice 选择 $x = 1$。黑板上写着 $0, 0, 0$。
- Bob 选择并删除 $1$ 个 $0$。黑板上写着 $0, 0$。
- Alice 选择并删除 $1$ 个 $0$。黑板上写着 $0$。
- Bob 选择并删除 $1$ 个 $0$。黑板上什么也没有了。

当双方都采取最优策略时，获胜者是 Bob。

**数据范围**

- $1 \le T \le 2 \times 10^5$
- $1 \le N \le 2 \times 10^5$
- $0 \le A_i \le 10^9$
- 所有测试用例的 $N$ 之和不超过 $2 \times 10^5$
- 输入均为整数

## 题解（共 10 篇，已抓取 10 篇）

### 题解 1：题解：AT_arc218_b [ARC218B] All Minus

- 作者：wrz_pussycat296（UID 1918972）
- 发布时间：2026-05-04 10:37
- 点赞：22
- 原文链接：https://www.luogu.com.cn/article/60jinvg1

## 思路

此题并不要求具体的位置，所以排序不会有影响，同时由于是整个数组一起减，所以两项的差不会变。

对每个数然后我们分 $4$ 种情况。

- 情况 1：如果这个数出现了一次，且上一个数只比这个数小 $1$，那么显然只能先手减一，后手消除。
- 情况 2：如果这个数出现了一次，且这一个数减上一个数大于二，那么先手可以选择一次减光，后手消除，也可以选择第一次减到就剩 $1$，后手只能减一，然后自己消除。此情况为被先手控制。
- 情况 3：如果这个数出现了多次，且上一个数只比这个数小 $1$，显然先手只能减一，后手可以一次消除，也可以留一个数让先手消除。此情况为被后手控制。
- 情况 4：如果这个数出现了多次，且这一个数减上一个数大于二，那么先手可以先把这些数都减成 $1$，后手只能减一，然后先手选择一次消除或留一个让后手消除，同样被先手控制。

所以，我们可以设 $b_i$ 为 $a_i-a_{i-1}$，如果遇到了一个 $b_i>1$，那么 Alice 之后可以控制自己是先手还是后手一直控制着全局，赢。

同样如果先遇到了 $b_i=0$，Bob 控制全场，赢。如果每一个 $b_i$ 都是 $1$ 那么显然也是 Bob 赢。

但我们要注意到一个特殊情况，如果第一个数是 $0$，那么 Alice 只能消除，所以此时如果先出现先手掌控全局则是 Bob 赢，先出现后手掌控全局则 Alice 赢，一直都没人控制则 Alice 赢，相当于答案反转。

## 代码

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
int T,n,a[200005],b,f;
signed main(){
    cin>>T;
    while(T--){
        b=0,f=0;
        cin>>n;
        for(int i=1;i<=n;i++){
            cin>>a[i];
        }
        sort(a+1,a+n+1);
        for(int i=1;i<=n;i++){
            if(a[1]==0){
                f=1;
            }
            if(a[i]-a[i-1]>1){
                b=1;
                break;
            }
            if(a[i]==a[i-1]&&i!=1)break;
        }
        if((b+f)%2==0)cout<<"Bob\n";
        else cout<<"Alice\n";
    }
}
```

[AC记录](https://atcoder.jp/contests/arc218/submissions/75489227)

---

### 题解 2：ARC218B

- 作者：Register_int（UID 406941）
- 发布时间：2026-05-03 22:08
- 点赞：16
- 原文链接：https://www.luogu.com.cn/article/l66p0q8v

需要理解的。

不妨直接顺着操作，看看会遇到什么情况：

1. 最小值为 $0$ 了。
   - 如果只有一个 $0$，那么删去 $0$ 后先后手交换。
   - 否则，此时先手可以自由选择是否换先。这就意味着，**假如后手有必胜策略，那么先手可以换先来让自己变成后手**。因此此时先手必胜。
2. 最小值不为 $0$。设其为 $x$。
   - 如果 $x=1$，那么全体 $-1$ 并删去最小值，先后手不变。
   - 否则，同之前的分析，先手可以自由换先，因此先手必胜。

模拟即可，若全删空都无法分出谁必胜，那么此时走最后一步的人获胜。总时间复杂度 $\mathcal{O}(n\log n)$。

```cpp
#include <bits/stdc++.h>

using namespace std;

typedef long long ll;

const int MAXN = 2e5 + 10;

int T, n, a[MAXN]; 

int main() {
	for (scanf("%d", &T); T--; ) {
		scanf("%d", &n);
		for (int i = 1; i <= n; i++) scanf("%d", &a[i]);
		if (n == 1) { puts(a[1] == 1 ? "Bob" : "Alice"); continue; }
		sort(a + 1, a + n + 1); int fl = 0;
		for (int i = 1, j = 0; i <= n; i++) {
			if (!a[i]) {
				if (a[i + 1]) fl ^= 1;
				else break;
			} else {
				if (a[i] > j + 1) break;
				else if (a[i] == a[i + 1]) { fl ^= 1; break; }
				else if (i == n) fl ^= 1;
				else j++;
			}
		}
		puts(fl ? "Bob" : "Alice");
	}
}
```

---

### 题解 3：题解：AT_arc218_b [ARC218B] All Minus

- 作者：fish_love_cat（UID 754021）
- 发布时间：2026-05-04 12:29
- 点赞：12
- 原文链接：https://www.luogu.com.cn/article/ekdt0mw5

我受不了了，都是什么人看错题然后做了半个小时不可做题啊！！！！

---

排序完做差分容易发现是先把小游戏玩完然后玩大游戏，每个游戏按顺序进行操作。

然后我们知道博弈论的必胜必败态是通过下面两点推出来的：

+ 能走到必败态的是必胜态。
+ 只能走到必胜态的是必败态。

那我们倒着按照游戏顺序进行操作。

首先如果局面只剩下 $0$，那么一波全部拿走就赢了。

如果局面没有零剩下一车相同的数：

+ 如果这个数是 $1$，那么只能变成一车 $0$，对面一波拿走，我方必败。
+ 否则剩一车 $1$ 给对面，对面必败我必胜。

那假设现在是原先局面多出来一车 $0$：

+ 原先局面是必败态，$0$ 全部拿走，丢给对面必败态，赢。
+ 原先局面是必胜态：
  + $0$ 只有一个，只能丢给对面必胜态，输。
  + $0$ 不止一个，丢给对面一个 $0$，对面必败我必胜。

那么假设现在是原局面下多出来一车数：

+ 原先局面是必败态：
  + 若多出来的是 $1$，只能给一车 $0$，送给对面必胜态，输。
  + 否则给对面一车 $1$，赢。
+ 原先局面是必胜态：
  + 如果只有一个数字，丢给对面一个 $0$，赢。
  + 否则如果有多个 $1$，只能给对面多个 $0$，输。
  + 否则给对面多个 $1$，赢。

按照上面的逻辑做就没了。笨蛋题。

注意特判边界不要 RE 以及不要把特判加错地方。

任何的修改在提交之前都要测样例 [/cf](https://atcoder.jp/contests/arc218/submissions/75486146)

```cpp
#include<bits/stdc++.h>
#define eps (1e-12)
#define inf ((int)1e18)
#define lowbit(x) ((x)&(-(x)))
#define mod 998244353
#define int long long
#define N 100005
using namespace std;
inline char get_char(bool op);
inline int read();
inline void print(int x);
inline int qpow(int a,int b=mod-2);
inline int gcd(int a,int b);
int a[200005];
inline void solve(){
    int n;
    cin>>n;
    int sum=0;
    for(int i=1;i<=n;i++)
    cin>>a[i],sum+=a[i]==0;
    sort(a+1,a+1+n);
    vector<pair<int,int>>ve;
    int lst=0;
    for(int i=1;i<=n;i++)
    if(a[i]){
        if(lst!=a[i])ve.push_back({a[i]-lst,1});
        else ve[ve.size()-1].second++;
        lst=a[i];
    }
    if(ve.empty()){
        cout<<"Alice\n";
        return;
    }
    reverse(ve.begin(),ve.end());
    bool qwq=ve[0].first!=1;
    for(int i=1;i<ve.size();i++){
        if(qwq){
            if(ve[i].second==1)qwq=1;
            else if(ve[i].first!=1)qwq=1;
            else qwq=0;
        }else qwq=ve[i].first!=1;
    }
    if(qwq){
        if(sum==1)cout<<"Bob\n";
        else cout<<"Alice\n";
    }else{
        if(sum==0)cout<<"Bob\n";
        else cout<<"Alice\n";
    }
}
signed main(){
    int t=1;
    t=read();
    while(t--)solve();
    return 0;
}
inline int gcd(int a,int b){
    int flc=min(__builtin_ctz(a),__builtin_ctz(b)),tmp;
    b>>=__builtin_ctz(b);
    while(a){
        a>>=__builtin_ctz(a);
        tmp=b-a;
        if(a<b)b=a;
        a=abs(tmp);
    }
    return (b<<flc);
}
inline char get_char(bool op=1){
    if(op)return getchar();
    static char buf[1000000],*p1=buf,*p2=buf;
    return p1==p2&&(p2=(p1=buf)+fread(buf,1,1000000,stdin),p1==p2)?EOF:*p1++;
}
inline int read(){
    int sum=0,fish=1;
    char c=get_char();
    while((c<'0'||c>'9')&&c!='-')c=get_char();
    if(c=='-')fish=-1,c=get_char();
    while(c>='0'&&c<='9')sum=sum*10+(c-'0'),c=get_char();
    return sum*fish;
}
inline void print(int x){
    if(x<0)putchar('-'),x=-x;
    if(x<10)putchar(x+'0');
    else print(x/10),putchar(x%10+'0');
}
inline int qpow(int a,int b){
	int ans=1;
	while(b){
		if(b&1)ans=ans*a%mod;
        a=a*a%mod;
        b>>=1;
	}
	return ans;
}
// 无力而缺乏内在的笑容。
// 费奥尔多第一次在这里见到提亚忒时，也看过那张灰暗的表情。

//「凭我没办法。我再怎么做都不能像珂朵莉学姊那样。不过，菈琪旭或许就有可能。她或许可以用妖精兵身分度过美好的一生。所以，我想将自己办不到的事，全部托付给她。」
```

---

### 题解 4：题解：AT_arc218_b [ARC218B] All Minus

- 作者：stripe_python（UID 928879）
- 发布时间：2026-05-04 14:40
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/5fd4bssv

花费 5min 得到关键观察，并梦游 1h 喜提 3 发罚时。

将游戏分为两个阶段：

- 减法段：设当前最小值为 $m$，则玩家选择 $[1,m]$ 中的整数；
- 清零段：设当前有 $m$ 个 $0$，则玩家选择 $[1,m]$ 个 $0$ 拿走。

因此可以游戏流程抽象为：现有 $k$ 堆石子，每堆石子的数目为 $a_1,a_2,\cdots,a_k$，操作方必须从第一堆里选择若干拿走，双方交替行动，拿完的人赢。

设当前考虑到第 $i$ 堆。若 $a_i \le 1$ 操作方只有一种选择，否则可以拿 $a_i-1$ 或 $a_i$ 个石子并进入 $i+1$ 轮，称这一操作为“交换先后手”。

我们注意到，若我方具有交换先后手的机会，则我方必胜。原因是如果对方有必胜策略，我方直接交换过来并采用对方的策略即可。如果你还不理解，可以去看 [BV1QCFYzwEKS](https://www.bilibili.com/video/BV1QCFYzwEKS)。

然后本人在这里梦游了 1h。事实上，我们找到第一个 $i$ 使得 $a_i \ge 2$，直接看 $i$ 的奇偶性就能判定。如果找不到就看 $k$ 的奇偶性。

```cpp line-numbers
const int N = 2e5 + 5;
int n, a[N];
vector<int> vec;
map<int, int> mp;

void _main() {
    cin >> n; vec.clear(), mp.clear();
    for (int i = 1; i <= n; i++) cin >> a[i], mp[a[i]]++;
    int x = count(a + 1, a + n + 1, 0);
    if (x > 1) return cout << "Alice\n", void();
    if (x > 0) vec.emplace_back(x);
    int last = 0;
    for (auto [v, c] : mp) {
        if (v == 0) continue;
        vec.emplace_back(v - last), vec.emplace_back(c), last = v;
    }
    for (int i = 0; i < (int)vec.size(); i++) {
        if (vec[i] > 1) return cout << (i % 2 == 0 ? "Alice" : "Bob") << '\n', void(); 
    }
    cout << (vec.size() % 2 ? "Alice" : "Bob") << '\n'; 
} 
```

---

### 题解 5：题解：AT_arc218_b [ARC218B] All Minus

- 作者：nbhs23a28（UID 1271868）
- 发布时间：2026-05-04 10:19
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/a7tofend

依旧简单题，只要不要博弈论学傻都能做吧。

首先显然可以先排序。容易发现当且仅当两种情形下 A 和 B 行为不是唯一的（“自由选择”），分别是当前最小值 $\ge 2$ 和当前 $0$ 个数 $\ge 2$。注意到 A 和 B 完全可以在一步做到底、留一手之间选择，使之能够操控下一次“自由选择”、获胜机会。所以我们只需模拟找出第一次“自由选择”并通过简单计数数组判定这是谁，就结束了。

---

### 题解 6：题解：AT_arc218_b [ARC218B] All Minus

- 作者：xuan_never（UID 1017253）
- 发布时间：2026-05-04 09:49
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/sz8iu4qf

## 思路
感受这么一个事情：在双方绝顶聪明的情况下，一个局面的先手必胜或后手必胜是唯一确定的。

如果由当前局面可以分出两种局面 $A,B$，且局面 $A$ 可以进行的操作是唯一的，且操作后到达局面 $B$，那么到达当前局面的人就必然获胜——因为他能够选择到达局面 $A$ 或 $B$，$A,B$ 中至少有一个是后手必胜。

于是考虑在本题中期望的“当前局面”是什么——  
**最小值为 0 且不唯一**或**最小值大于 1**。

## 做法
当然是先排序……然后直接模拟。

[参考实现](https://atcoder.jp/contests/arc218/submissions/75498162)。

---

### 题解 7：题解：AT_arc218_b [ARC218B] All Minus

- 作者：DrDuck（UID 1517090）
- 发布时间：2026-05-04 07:40
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/26amh2ik

记忆化搜索。我们记 Alice 为 $1$，Bob 为 $0$。将原序列降序排序，设 $f(p,r,d,s)$ 为当前是玩家 $p$ 操作，最靠后的非零数位置为 $r$，当前所有数一共减了 $d$，末尾有 $s$ 个零，最后谁赢。

每次进入记忆化搜索时先跑一个循环调整指针 $r$ 的位置，以保证当前的 $r$ 指向的是非零数。

- 如果 $s \ne 0$，那么我们不妨发现：

  - 如果 $s = 1$，那么当前选手只能把这个删掉，返回 $f(1-p,r,d,0)$。
  - 反之，当前选手可以控制自己在所有后导零删完之后自己处于先手地位还是后手地位，返回对于 $p$ 来说 $f(p,r,d,0)$ 与 $f(1-p,r,d,0)$ 更优的那个。
- 反之如果 $r=0$，返回 $1-p$。
- 反之需要进行减操作。

  - 如果 $A_r - d = 1$，那么当前选手只能减 $1$，返回 $f(1-p,r-1,A_r,s+1)$。
  - 反之，当前选手可以控制自己在这个数归零之后自己处于先手地位还是后手地位，返回对于 $p$ 来说 $f(p,r-1,A_r,s+1)$ 与 $f(1-p,r-1,A_r,s+1)$ 更优的那个。

由于每次操作总会有数变成 $0$ 或被删除，而数字的量级是 $O(N)$ 的，因此状态数 $O(N)$。我这里为了方便使用 map 进行记忆化，时间复杂度是 $O(N \log N)$ 的。
:::success[CODE]
赛时代码，比较仓促，有一些不必要的代码段其实是可以简化的，仅供参考。
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int maxn = 2e+5 + 5;
int T, n;
int a[maxn];
map<tuple<int, int, int>, int> mp;
int solve(int p, int r, int d, int res) {
    if (mp.count({p, r, res})) return mp[{p, r, res}];
    while (r && a[r] - d == 0) {
        r--;
        res++;
    }
    if (res) {
        if (res == 1) return mp[{p, r, res}] = solve(p ^ 1, r, d, 0);
        int x = solve(p, r, d, 0), y = solve(p ^ 1, r, d, 0);
        return mp[{p, r, res}] = p ? max(x, y) : min(x, y);
    }
    if (r == 0) return mp[{p, r, res}] = p ^ 1;
    if (a[r] - d == 1) return mp[{p, r, res}] = solve(p ^ 1, r - 1, a[r], res + 1);
    int x = solve(p, r - 1, a[r], res + 1), y = solve(p ^ 1, r - 1, a[r], res + 1);
    return mp[{p, r, res}] = p ? max(x, y) : min(x, y);
}
void GOGOGO() {
    cin >> n;
    mp.clear();
    for (int i = 1; i <= n; i++) cin >> a[i];
    sort(a + 1, a + n + 1, [](int x, int y){return x > y;});
    int cnt = 0;
    while (n && !a[n]) {
        cnt++;
        n--;
    }
    cout << (solve(1, n, 0, cnt) ? "Alice" : "Bob") << '\n';
}
signed main() {
    ios::sync_with_stdio(0);
    cin.tie(0);
    cout.tie(0);
    cin >> T;
    while (T--) GOGOGO();
    return 0;
}
```
:::

---

### 题解 8：题解：AT_arc218_b [ARC218B] All Minus

- 作者：_pig_（UID 989034）
- 发布时间：2026-05-04 15:49
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/f68jkhxj

$\Large\text{Solution}$

比较简单的博弈题，其实样例把所有情况都告诉你了。（除了初始的 $0$）。

先看开始的 $0$，如果有多个，则 Alice 可以任选先后手（留 $0/1$ 个 $0$），则 Alice 必赢。

否则如果有一个，交换先后手。（后面就都说先后手了，因为不知道是谁）。

如果是第三组样例（`1 2 3 4...`） 这样的情况，发现先手只能每次 $-1$，然后后手删一个 $0$，后手必胜。

如果先出现了连续相同数（`1 2 3 3 4 6...` 或第二组样例 `1 1 1`），那么先手只能依次 $-1$ 后留多个 $0$ 给后手，则后手必胜。

如果先出现了不连续的正整数（`1 2 4 5...` 或第一组样例 `2`），则先手可以选择把这个数减成 $0/1$，则先手必胜。

总结：**谁能自由选择接下来的先后手谁赢**。

$\Large\text{Code}$
```cpp
#include <bits/stdc++.h>
//#define int long long
#define x first
#define y second
using namespace std;
typedef long long ll;
typedef unsigned long long ull;
typedef pair <int, int> pii;
typedef pair <int, pii> piii;
const double PI = acos (-1);
const double eps = 1e-10;
const int N = 2e5 + 10, M = 2e5 + 10;
//const int mod = 1e9 + 7;
//const int mod = 998244353;
int a[N], cnt[N], cur;
signed main()
{
    cin.tie (0), cout.tie (0);
    ios :: sync_with_stdio (false);
    int t;
    cin >> t;
    while (t--)
    {
        int n;
        cin >> n;
        cur = 0;
        for (int i = 1; i <= n; i++)
            cin >> a[i], cnt[i] = 0;
        sort (a + 1, a + n + 1);
        a[0] = -1;
        for (int i = 1; i <= n; i++)
            if (a[i] != a[i - 1]) ++cur, a[cur] = a[i], cnt[cur] = 1;
            else cnt[cur]++;
        a[0] = 0;
        string ans = "";
        string now = "Alice";
        bool flag = true;
        for (int i = 1; i <= cur; i++)
        {
            if (a[i] == 0)
            {
                if (cnt[i] >= 2)
                {
                    ans = "Alice";
                    break;
                }
                else now = "Bob";
                continue;
            }
            if (a[i] - a[i - 1] == 1)
            {
                if (cnt[i] != 1)
                {
                    if (now == "Bob") ans = "Alice";
                    else ans = "Bob";
                    flag = false;
                    break;
                }
            }
            else
            {
                flag = false;
                ans = now;
                break;
            }
        }
        // cout << cur << " " << "\n";
        // cout << flag << " " << now << " " << ans << "\n";
        if (flag && ans == "")
        {
            if (now == "Bob") ans = "Alice";
            else ans = "Bob";
        }
        cout << ans << "\n";
    }
    return 0;
}
```

---

### 题解 9：[AT_arc218_b] [ARC218B] All Minus 题解

- 作者：aeiouaoeiu（UID 475432）
- 发布时间：2026-05-04 13:45
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/233tx239

将 $a$ 按升序排序，容易发现消除顺序形如 $a_1,a_2,\ldots,a_n$，考虑一个极长颜色段 $a_l=a_{l+1}=\cdots=a_r$，那么玩家需要根据 $a[r+1,n]$ 的子游戏是哪一方赢，尝试控制自己变成那一方。

下设 $r-l+1=a,a_l=b$，且 $a[l,n]$ 子游戏先手为 Alice。分类讨论 $a[r+1,n]$ 的先手是谁。

- $b=0$。
  - $a=1$：只能是 Bob。
  - $a>1$：Alice 可以选择一次性消除所有 $0$，先手变为 Bob；也可以消除到只有一个 $0$，先手还是 Alice。即 Alice 可以控制先手。
- $b=1$。
  - $a=1$：只能是 Alice。
  - $a>1$：Alice 只能将这一段变为 $0$，此时变回 $b=0,a>1$ 的情况，Bob 可以控制先手。
- $b>1$。
  - $a=1$：Alice 将 $b$ 削减到 $0/1$，可以控制先手。
  - $a>1$：Alice 将 $b$ 削减到 $1$，Bob 只能将其变为 $b=0,a>1$ 的局面，此时 Alice 可以控制先手。

根据 $a[r+1,n]$ 的胜负情况，可控制先手的一方总能选择使自己胜利的策略。根据以上情况从后往前推即可。

:::info[code]
```cpp
#include<bits/stdc++.h>
#define pb emplace_back
#define mp make_pair
using namespace std;
typedef long long ll;
typedef double db;
const ll maxn=300007,ee=1e18,p=998244353;
ll n,a[maxn];
string solve(void){
	sort(a+1,a+1+n);
	ll stt=0;
	for(ll r=n,l,A,B;r>=1;r=l-1){
		for(l=r;l>=2&&a[l-1]==a[r];l--);
		A=r-l+1,B=a[r]-a[l-1];
		if(stt==0){
			if(B!=1) stt=1;
		}else{
			if((A>1&&B==1)||(B==0&&A==1)) stt=0;
		}
	}
	return (stt?"Alice":"Bob");
}
int main(void){
    //freopen("data.in","r",stdin);
    //freopen("data.out","w",stdout);
    ios::sync_with_stdio(0);
    ll T=1; cin>>T;
    for(;T--;){
    	cin>>n;
    	for(ll i=1;i<=n;i++) cin>>a[i];
    	cout<<solve()<<"\n";
    }
    return 0;
}
```
:::

---

### 题解 10：ARC218B 题解

- 作者：wyyinput（UID 1077933）
- 发布时间：2026-05-04 10:03
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/7tia87ne

首先，显然地，对于任何一种序列，一定有一方必胜。所以，如果某人能决定操作的先后手，那么他一定能赢。

对 $A$ 排序是显然地。

因为删除 $0$ 可以删任意个，所以不妨从 $0$ 的数量分讨。令 $A$ 中有 $X$ 个 $0$。

1. $X \ge 2$  
   因为此时先手可以将 $0$ 的数量删至零或一个，而删至一个时，后手必须把这个 $0$ 删除，相当于先手可以决定把 $0$ 删完后的 $A$ 的先后手，先手必胜，输出 `Alice`。

2. $X = 1$ 或 $X=0$  
   由于先手只能删除 $0$，所以答案和去掉 $0$ 的序列答案一定相反。所以只讨论 $X=0$ 的情况就行了。此时默认 $A$ 已从小到大排序。

   - $A_1 > 1$  
     显然，先手可以将 $A_1$ 减至 $0$ 或 $1$，同理 $X \ge 2$，先手必胜，输出 `Alice`。
   - 对于所有 $i$ 满足 $A_i = i$  
     此时操作固定，后手必胜，输出 `Bob`。
   - 存在 $i$（$1 \le i < n$）使得 $A_i + 1 \ne A_{i + 1}$（如有多个，找到最小的 $i$）

     - $A_i = A_{i + 1}$  
       与 $X \ge 2$ 同理，先手被动，输出 `Bob`。
     - $A_i + 1 > A_{i + 1}$  
       与 $A_1 > 1$ 同理，先手主动，输出 `Alice`。

[代码](https://atcoder.jp/contests/arc218/submissions/75488914)。

---

