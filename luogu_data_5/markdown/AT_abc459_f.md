# AT_abc459_f [ABC459F] -1, +1

- 难度：提高+/省选−（difficulty=5）
- 标签：贪心, 前缀和, 单调栈
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc459_f

## 题目描述

给定一个长度为 $N$ 的非负整数序列 $A = (A_1, A_2, \ldots, A_N)$。

你可以对 $A$ 执行以下操作零次或多次：

- 选择一个满足 $1 \le i \le N-1$ 的整数 $i$，将 $A_i$ 减少 $1$，同时将 $A_{i+1}$ 增加 $1$。

请你求出，至少需要多少次操作，才能使 $A$ 变成严格递增的序列。

可以保证答案小于 $2^{63}$。

有 $T$ 组测试数据，请依次解决每组数据。

## 输入格式

输入从标准输入给出，格式如下：

> $T$

> $\text{case}_1$

> $\text{case}_2$

> $\vdots$

> $\text{case}_T$

第 $i$ 组（$1 \le i \le T$）测试数据 $\text{case}_i$ 的格式如下：

> $N\ A_1\ A_2\ \ldots\ A_N$

## 输出格式

请按顺序输出每组测试数据的答案，每个答案占一行。

## 样例

### 样例输入 #1

```text
4
3
0 1 0
4
4 6 3 5
7
1 2 3 4 5 6 7
10
11 9 1 3 17 19 10 19 17 3
```

### 样例输出 #1

```text
3
5
0
78
```

## 提示

### 样例解释 1

考虑第一组测试数据。

通过如下操作，可以用三次操作将 $A$ 变成严格递增的序列：

- 选择 $i=1$，$A$ 变为 $(-1, 2, 0)$。
- 选择 $i=2$，$A$ 变为 $(-1, 1, 1)$。
- 选择 $i=2$，$A$ 变为 $(-1, 0, 2)$。

无法在更少的操作次数内使 $A$ 严格递增，因此输出 $3$。

### 数据范围

- $1 \le T \le 3 \times 10^5$
- $1 \le N \le 2 \times 10^5$
- $0 \le A_i \le 10^9$
- 所有测试数据中 $N$ 的总和不超过 $6 \times 10^5$
- 所有输入值均为整数。

由 ChatGPT 5 翻译

## 题解（共 10 篇，已抓取 10 篇）

### 题解 1：AT_abc459_f 题解

- 作者：Moya_Rao（UID 814130）
- 发布时间：2026-05-24 20:19
- 点赞：35
- 原文链接：https://www.luogu.com.cn/article/mmk7mghg

我说这个 F 好难。

我说这个 F 的名字居然不叫 `--,++`。

我说这个 F 不是我能做的题。

我说这个 F 被我 ctj 过掉了。

真的吗？

---

题目要求严格递增，啊，这个不太好弄，我们可以想点办法，令 $b_i = a_i - i$，这样就能把原问题让 $a$ 严格递增转化成 $b$ 严格不下降了。

显然原来的操作 $a_i \gets a_i - 1,a_{i+1} \gets a_{i+1} + 1$ 在 $b$ 数组上的效果是**完全一样的**。

我们不难~~其实很难~~发现，有一个很巧妙的转化，就是说当我们变化 $b_i \gets b_i - 1,b_{i+1} \gets b_{i+1} + 1$ 时，$\sum_{i=1}^{n} (b_i \times i)$ **恰好增加了 $1$**。

于是，假设最后把 $b$ 数组变为了 $b^{\prime}$ 数组，那么要输出的答案（操作次数）就是

$$\sum_{i=1}^{n} (b^{\prime}_i \times i) - \sum_{i=1}^{n} (b_i \times i)$$

啦。非常厉害的一个转化！

由于 $\sum_{i=1}^{n} (b_i \times i)$ 是固定的，所以我们要做的就是最小化 $\sum_{i=1}^{n} (b^{\prime}_i \times i)$，也就是在满足严格不下降的前提下，确保数字尽可能集中在数组**左侧**。

当左侧数值不超过右侧数值时，已满足单调性，不需改动；而当左侧数值大于右侧数值时，破坏了单调性，需要将两部分合并为一部分重新分配数值。

如何重新分配才最优？不就是希望极差最小嘛，那我们尽可能平均分地分配就行了。

具体实现上，可以用类似单调栈的思想，从左往右依次把每个 $b_i$ 看做一个单独的块进行插入，单调性被破坏时合并，最后还原整个 $b^{\prime}$ 数组并算出权值 $\sum_{i=1}^{n} (b^{\prime}_i \times i)$ 即可得到最终答案啦！

::::success[code && [submission](https://atcoder.jp/contests/abc459/submissions/76109290)]
```cpp
#include<bits/stdc++.h>
#define LL long long
#define UInt unsigned int
#define ULL unsigned long long
#define LD long double
#define pii pair<int,int>
#define pLL pair<LL,LL>
#define pDD pair<LD,LD>
#define fr first
#define se second
#define pb push_back
#define isr insert
#define _i128 __int128
using namespace std;
const int N = 2e5+5;
LL T,n,a[N],b[N],res,ans;
vector<pLL> st;
LL read(){
    LL su=0,pp=1;char ch=getchar();
    while(ch<'0'||ch>'9'){if(ch=='-')pp=-1;ch=getchar();}
    while(ch>='0'&&ch<='9'){su=su*10+ch-'0';ch=getchar();}
    return su*pp;
}
pLL operator + (const pLL &A , const pLL &B){
    return {A.fr+B.fr,A.se+B.se};
}
pLL div_(LL x,LL y){
    LL u=x/y,v=x%y;
    if(v<0)u--,v+=y;return {u,v};
}
LL firs_(pLL p){
    return div_(p.fr,p.se).fr;
}
LL secon_(pLL p){
    auto [u,v]=div_(p.fr,p.se);
    return u+(v!=0);
}
int main(){
    T=read();
    while(T--){
        n=read();
        res=0,ans=0;
        for(int i=1;i<=n;i++)
            a[i]=read(),
            b[i]=a[i]-i,res+=i*b[i];
        st.clear();
        for(int i=1;i<=n;i++){
            pLL now={b[i],1};
            while(!st.empty()&&secon_(st.back())>firs_(now))
                now=now+st.back(),st.pop_back();
            st.push_back(now);
        }
        int id=0;
        for(auto [sum,cnt]:st){
            auto [dv,yu]=div_(sum,cnt);
            for(int i=1;i<=cnt-yu;i++)ans+=(++id)*dv;
            for(int i=1;i<=yu;i++)ans+=(++id)*(dv+1);
        }
        cout<<ans-res<<"\n";
    }
    return 0;
}
```
::::

---

### 题解 2：AT_abc459_f [ABC459F] -1, +1 题解

- 作者：zrl123456（UID 1115784）
- 发布时间：2026-05-26 21:18
- 点赞：9
- 原文链接：https://www.luogu.com.cn/article/m8p382h9

:::::success[Hint 1]
考虑刻画出一个我们需要最优化的定量的（好看的？）式子，方便我们进行计算最终代价。
:::::
:::::success[Hint 2]
我们考虑将其刻画到坐标系上观察，先不考虑答案为整数，最后再扩展。
:::::
#### 对应 Hint 1：  
我们考虑经典操作把严格上升变为不递减，具体地，我们令 $a_i\leftarrow a_i-i$，这样就好了。  

接下来，我们考虑拆贡献。我们考虑对每个位置分别拆贡献，我们对每个位置计算从这个位置的前面跑到了后面，我们注意到有几个跑到了后面前缀和就会减少几，那么我们设 $s_i$ 为 $a_i$ 的前缀和，$s'_i$ 为 $a'_i$ 的前缀和，那么最终答案可以表示为：
$$\sum_is_i-s'_i$$
那么我们只需要最大化 $\sum_is'_i$。
#### 对应 Hint 2：  
我们不妨把 $(i,s_i)$ 刻画到坐标系上来，然后我们要求我们最终的 $a'_i$ 是单调不减的，那么我们的 $s'_i$ 就是一个下凸包，我们求出下凸包后容易发现这上面的点正是每个位置的 $s'_i$ 的上界，如果不考虑整数那么答案我们就已经得到了。  

下面是一个参考示例：

![](https://cdn.luogu.com.cn/upload/image_hosting/s8ralb87.png)  

那么如果多了一个整数限制咋办，直接下取整吗？  

实际上是不行的，因为这样就不满足下凸包限制了，那么我们不妨就把多余的数加到后缀上，以此满足下凸包限制。  

下面是一个参考示例：

![](https://cdn.luogu.com.cn/upload/image_hosting/0e4jdi5m.png)  

这样我们就做完了这道题。  
时空复杂度为 $\Theta(n)$。  

:::::success[code]
```cpp
#include<bits/stdc++.h>
#define inl inline
#define int long long
#define lll __int128
#define fst ios::sync_with_stdio(0);cin.tie(0);cout.tie(0);
#define rep(i,x,y) for(int i=x;i<=(y);++i) 
#define per(i,x,y) for(int i=x;i>=(y);--i)
#define rpr(i,x,y,z) for(int i=x;i<=(y);i+=z)
#define epe(i,x,y,z) for(int i=x;i>=(y);i-=z)
#define repe(i,x,y) for(i=x;i<=(y);++i) 
#define endl '\n'
#define INF 1e16
#define pb push_back
#define pob pop_back
#define pf push_front
#define pof pop_front 
#define fi first
#define se second
#define lcm(x,y) x/__gcd(x,y)*y
#define ull unsigned long long
#define prr make_pair
#define pii pair<int,int> 
#define gt(s) getline(cin,s)
#define at(x,y) for(const auto &x:y)
#define ff fflush(stdout)
#define mt(x,y) memset(x,y,sizeof(x))
#define idg isdigit
#define fp(s) string ssss=s;freopen((ssss+".in").c_str(),"r",stdin);freopen((ssss+\
".out").c_str(),"w",stdout);
#define sstr stringstream 
#define all(x) x.begin(),x.end()
#define mcy(a,b) memcpy(a,b,sizeof(b))
#define ui unsigned
#define si signed
#define eb emplace_back
#define pff(x) ((x)*(x))
#define eush emplace
#define double long double
#define pdi pair<double,int>
#ifdef __unix__
#define gc getchar_unlocked
#else
#define gc _getchar_nolock
#endif
#ifdef __unix__
#define pc putchar_unlocked
#else
#define pc _putchar_nolock
#endif
using namespace std;
const int N=2e5+5;
int a[N],sum[N];
inl bool check(int x,int y,int z){
	return (a[y]-a[x]+y-x-1)/(y-x)<=(a[z]-a[y])/(z-y);
}
inl void solve(){
	int n,l=0,ans=0;
	cin>>n;
	vector<int>g;
	rep(i,1,n) cin>>a[i];
	rep(i,1,n) sum[i]=0;
	rep(i,1,n) a[i]+=n-i;
	rep(i,1,n) a[i]+=a[i-1];
//	rep(i,1,n) cout<<a[i]<<' ';
//	cout<<endl;
	g.pb(0);
	rep(i,1,n){
		while((int)g.size()>=2&&!check(g[(int)g.size()-2],g[(int)g.size()-1],i)) g.pob();
		g.pb(i);
	} 
//	at(x,g) cout<<x<<' ';
//	cout<<endl; 
	rep(i,1,n){
		while(l<(int)g.size()-1&&g[l+1]<=i) ++l;
		if(g[l]!=i){
			sum[i]=sum[i-1]+(a[g[l+1]]-a[g[l]]+i-g[l]-1)/(g[l+1]-g[l]);
			ans+=a[i]-(a[g[l]]+sum[i]);
//			cout<<a[g[l]]+sum[i]<<' ';
		}
//		else cout<<a[i]<<' ';
	}
//	cout<<endl;
	cout<<ans<<endl;
}
signed main(){
	fst;
	int t;
	cin>>t;
	while(t--) solve();
	return 0;
} 
```
:::::

---

### 题解 3：题解 AT_abc459_f

- 作者：Expert_Dream（UID 768530）
- 发布时间：2026-05-24 14:45
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/pre4m1m4

考虑贪心过程实质：实际上是 $A_i \to A_{i+1}$ 传递了 $1$。

考虑以最优的贪心策略操作完后的序列应该是这样的：

$$\{X_1,X_1+1,\cdots,(X_1+Y_1) , X_2,X_2+1,\cdots,(X_2+Y_2),\cdots\}$$

不妨将 $A_i \to A_i - i$，严格递增转化成非递减。

这样贪心策略操作完后应该为：

$$\{ X_1,\cdots,X_1,X_2,\cdots,X_2,\cdots ,X_k \}$$

即若干个元素相等的块，其中 $X_i < X_{i+1}$。

考虑用单调栈维护贪心过程。

单调栈维护每一个块的 $\{\operatorname{total},\operatorname{len}\}$。考虑从后往前加入块时，然后单调栈里从栈顶到栈底的块 $\left\lfloor\frac{\operatorname{total}}{\operatorname{len}}\right\rfloor$ 是单调**递增**的。

当前将插入 $\{\operatorname{newtotal},\operatorname{newlen}\} = \{A_i,1\}$，栈顶的块为 $\{\operatorname{total},\operatorname{len}\}$。

若栈顶块的**平均数**小于新加入的块**平均数**：

$$\left\lfloor\frac{\operatorname{total}}{\operatorname{len}}\right\rfloor < \left\lceil\frac{\operatorname{newtotal}}{\operatorname{newlen}}\right\rceil$$

则合并两个块，即：$\operatorname{newtotal} \to \operatorname{newtotal} + \operatorname{total},\operatorname{newlen} \to \operatorname{newlen} + \operatorname{len}$ 然后在栈顶弹出 $\{\operatorname{total},\operatorname{len}\}$。直到栈顶的平均数大于它为止。

然后贪心算完每一个块的平均数后，考虑去分配它们。具体地，在一个块 $\{\operatorname{total},\operatorname{len}\}$ 内，将他分成：

$$\{ \left\lfloor\frac{\operatorname{total}}{\operatorname{len}}\right\rfloor, \cdots, \left\lfloor\frac{\operatorname{total}}{\operatorname{len}}\right\rfloor, \left\lceil\frac{\operatorname{total}}{\operatorname{len}}\right\rceil,\cdots,\left\lceil\frac{\operatorname{total}}{\operatorname{len}}\right\rceil\}$$

然后再去对比原数组去算贡献即可。

目前已知最优的答案方案，则倒回去考虑如何构造最优方案。

考虑到 $A_i \to A_{i+1}$ 定向传递性。所以记 $S$ 为 $A$ 的前缀和数组，$T$ 为目标答案的前缀和数组。那么显然会有 $\forall S_i \ge T_i$。

设 $E_i = S_i - T_i$，那么 $\forall E_i \ge 0$，考虑每一个操作对 $E$ 的贡献。发现，如果对 $A_i \to A_{i+1}$ 操作时，$E_i \to E_i+1$。

所以答案就是 $\sum E$。

[code](https://atcoder.jp/contests/abc459/submissions/76087236)。

---

### 题解 4：题解：AT_abc459_f [ABC459F] -1, +1

- 作者：starish（UID 1111160）
- 发布时间：2026-05-25 16:17
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/dik9cskq

其实令每个 $a_i - i$ 是非必要的，这里给出一种做法，无需这样处理。

**思路**

注意到操作「选 $i$，令 $A_i$ 减 $1$，$A_{i+1}$ 加 $1$」可以链式传递。因此花费 $i - j$（$i > j$）的代价，可以实现 $A_j$ 减 $1$，$A_i$ 加 $1$。

核心贪心思想：从左到右依次确定每个位置的最终值。维护变量 $lst$ 表示当前前缀最后一个位置的最终值，以及一个栈来记录「哪些位置还有多余的量可以向右输送」。

**栈的定义**

栈中存储二元组 $(pos, limit)$，表示位置 $pos$ 当前还能向右提供 $limit$ 个单位，即还能减少 $limit$ 次而不破坏已有的严格递增结构。

栈中下标从底到顶递增，这保证了栈顶总是离当前位置最近的资源点。

**分两种情况处理位置 $i$（设 $nw = a_i$）**

1. **情况 $1$：$nw > lst$**

当前位置已经满足严格递增。此时位置 $i$ 最多还能减少 $nw - lst - 1$ 次，减到 $lst + 1$ 仍然合法，所以若该值大于 $0$，将 $(i, nw - lst - 1)$ 压栈。

2. **情况 $2$：$nw \le lst$**

当前位置不合法，需要从前面的资源点取单位来补。由于距离越近代价越小，优先使用栈顶。

设栈顶为 $(j, lmt)$。从位置 $j$ 使用一次的效果是：

- $nw$ 增加 $i - j$。因为这 $1$ 个单位从 $j$ 出发，经过 $j + 1, j + 2, \dots, i - 1$，每一步都会让下一个位置的可用量增加 $1$，最终对位置 $i$ 的净贡献是 $i - j$。
- $lst$ 减少 $1$。位置 $j$ 减少后，整个已处理前缀的末尾值会下降 $1$。
- 代价增加 $1 + 2 + \dots + (i - j) = \dfrac{(i - j)(i - j + 1)}{2}$。

因此连续使用 $lmt$ 次的总效果为：

- $nw$ 增加 $lmt \times (i - j)$。
- $lst$ 减少 $lmt$。
- 答案增加 $\dfrac{lmt \times (i - j) \times (i - j + 1)}{2}$。

**判断是否需要全部用完**

若全部用完后仍有 $nw \le lst$，即：

$$
nw + lmt \times (i - j) \le lst - lmt
$$

则直接全部使用，继续弹栈取下一个资源点。

否则，只需要部分使用。此时批量计算：

每使用一次，$nw$ 与 $lst$ 的差距减少 $(i - j) + 1$。设需要先做 $k$ 次完整使用：

```cpp
k = (lst + 1 - nw) / (i - j + 1)
```

做完 $k$ 次后更新 $nw$、$lst$、$ans$。

此时若 $nw > lst$，则剩余 $lmt - k$ 次可用量压回栈，处理结束。

若仍有 $nw \le lst$，则还需要最后一次「不完整推进」：

- 再消耗原位置 $1$ 次可用量，剩余 $lmt - k - 1$ 压回栈。
- 这次推进不需要一路推到位置 $i$，只需推到某个中间位置 $nj = j + (lst + 1 - nw)$，即可让 $nw$ 刚好超过 $lst$。
- 推进过程的代价是一个等差数列：首项 $i - j$，末项 $i - (nj - 1)$，共 $nj - j$ 项。

推进完成后：

- 若 $nj = i$：可用点恰好推到了当前位置本身，此时 $lst$ 还需再减 $1$，当前位置产生新的可用量 $nw - lst - 1$，压栈。
- 若 $nj < i$：在中间位置 $nj$ 产生了 $1$ 次新的可用量，将 $(nj, 1)$ 压栈。

**复杂度分析**

每个位置至多产生常数个栈元素，每个栈元素至多被弹出一次。所有操作均为 $O(1)$ 的算术运算。

总时间复杂度为 $O(n)$，空间复杂度为 $O(n)$。

**代码**

```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long

int n, a[200010], ans;
stack<pair<int, int>> stk;

void sol() {
    cin >> n;
    for (int i = 1; i <= n; i++) cin >> a[i];
    ans = 0;
    while (!stk.empty()) stk.pop();
    int lst = -(int)1e7;

    for (int i = 1; i <= n; i++) {
        int nw = a[i];
        if (nw > lst) {
            // 当前已合法，多余量入栈。
            if (nw - lst - 1)
                stk.push({i, nw - lst - 1});
        } else {
            // 需要从前面资源点补充。
            while (!stk.empty()) {
                auto [j, lmt] = stk.top();
                stk.pop();
                if (nw + lmt * (i - j) > lst - lmt) {
                    // 部分使用：先做 k 次完整轮。
                    int k = (lst + 1 - nw) / (i - j + 1);
                    nw += k * (i - j);
                    lst -= k;
                    ans += (i - j + 1) * (i - j) / 2 * k;
                    if (nw > lst) {
                        // 已合法，剩余压回。
                        if (lmt - k) stk.push({j, lmt - k});
                    } else {
                        // 最后一次不完整推进。
                        if (lmt - k - 1) stk.push({j, lmt - k - 1});
                        int nj = j + (lst + 1 - nw);
                        nw += nj - j;
                        ans += (i - j + i - (nj - 1)) * (nj - j) / 2;
                        if (nj == i) {
                            lst--;
                            stk.push({nj, nw - lst - 1});
                        } else {
                            stk.push({nj, 1});
                        }
                    }
                    break;
                } else {
                    // 全部用完仍不够，整块使用。
                    nw += (i - j) * lmt;
                    lst -= lmt;
                    ans += (i - j + 1) * (i - j) / 2 * lmt;
                }
            }
        }
        lst = nw;
    }
    cout << ans << '\n';
}

signed main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int T;
    cin >> T;
    while (T--) sol();
    return 0;
}
```

*注：本文题解排版与逻辑梳理符合洛谷题解规范。生成式 AI（GenAI）辅助了排版与内容润色。*

---

### 题解 5：题解：AT_abc459_f [ABC459F] -1, +1

- 作者：lzm2025（UID 1819921）
- 发布时间：2026-05-25 13:25
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/ntxnod8g

赛时没调出来，掉大 rating 了。

## 题意简述
给定一个序列 $\{a_n\}$。定义一次操作为选定一个 $i(1 \le i < n)$，使 $a_i \gets a_i - 1$ 且 $a_{i+1} \gets a_{i+1} + 1$。问最少多少次操作可以使 $\{a_n\}$ 严格单调递增。

## 思路
原操作在前缀和数组 $\{p_n\}$ 上等价于 $p_i \gets p_i - 1$，而前缀和数组最终要变成凸包。

设操作后的序列为 $\{a'_n\}$，则答案为：

$$\sum_{i=1}^n (\sum_{j=1}^i a_j - \sum_{j=1}^i a'_j) = \sum_{i=1}^n (n-i+1)(a_i - a'_i)$$

我们把前缀和数组按照凸包变成一条条线段。由于操作后数组总和不变且要求单调递增，根据上述公式，一条线段内的数应当尽可能接近。根据贪心，最优的方案应当是相邻两个数之间的差尽可能是 $1$，再把多余的补在最后以确保单调性。

假设一条线段总和为 $s$，元素个数为 $c$。令 $b = \lfloor \dfrac{s - \frac{c(c-1)}{2}}{c}\rfloor$，我们先按照 $b,b+1,\dots,b+c-1$ 分配。此时还剩下 $(s - \frac{c(c-1)}{2}) \bmod c$ 没有分配，将所有 $i$ 满足 $i > c - (s - \frac{c(c-1)}{2}) \bmod c$ 的位置加 $1$。

按照这种方案，首元素为 $b$，末元素为 $b + c - 1 + [c \nmid s - \frac{c(c-1)}{2}]$。如果前一条线段的末元素大于等于后一条线段的首元素则需要合并两条线段，总和和数量都相加。

得到所有线段后对每条线段按最优的的方法还原出操作后的数组，代入公式计算即可。由于每个元素最多进出凸包一次，时空复杂度均为 $O(n)$。

## 代码
注意 C++ 默认向 $0$ 取整。
```cpp
#include <bits/stdc++.h>
using namespace std;
using ll = long long;
ll fldiv(ll a, int b) { // 向负无穷取整除法
  if (a >= 0)
    return a / b;
  else
    return (a - b + 1) / b;
}
struct node {
  ll sum; // 总和
  int cnt; // 数量
  node(ll s = 0, int c = 0) : sum(s), cnt(c) {}
  node operator+(const node &oth) const { // 合并
    return node(sum + oth.sum, cnt + oth.cnt);
  }
  inline ll fstslp() { return fldiv(sum - ((cnt * (cnt - 1ll)) >> 1), cnt); } // 首元素
  inline ll lstslp() { // 末元素
    ll rem = sum - ((cnt * (cnt - 1ll)) >> 1);
    return fldiv(rem, cnt) + cnt - 1 + (rem % cnt != 0);
  }
};
int t, n;
ll a[200007];
vector<node> s; // 凸包
node cur;
ll psa, psr, ans;
ll rem, ex, q;
signed main() {
  cin.tie(nullptr);
  cout.tie(nullptr);
  ios::sync_with_stdio(false);
  cin >> t;
  while (t--) {
    cin >> n;
    psa = psr = ans = 0;
    for (int i = 1; i <= n; i++) {
      cin >> a[i];
      psa += a[i];
      ans += psa;
    }
    s.clear();
    for (int i = 1; i <= n; i++) {
      cur = node(a[i], 1); // 新线段只有一个元素
      while (!s.empty() && s.back().lstslp() >= cur.fstslp()) {
        cur = cur + s.back();
        s.pop_back();
      }
      s.emplace_back(cur);
    }
    for (auto x : s) {
      rem = x.sum - ((x.cnt * (x.cnt - 1ll)) >> 1);
      q = fldiv(rem, x.cnt);
      ex = rem - q * x.cnt;
      for (int i = 1; i <= x.cnt; i++) {
        psr += q + i - 1 + (i > x.cnt - ex); // 新元素
        ans -= psr;
      }
    }
    cout << ans << '\n';
  }
}
```

---

### 题解 6：题解：AT_abc459_f [ABC459F] -1, +1

- 作者：cheng2010（UID 1045879）
- 发布时间：2026-05-25 22:10
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/1ljvmfwn

维护连续段的 trick，之前有点忘了。

考虑最终的形式一定是 $\{\{al_1\sim ar_1\},\{al_2\sim ar_2\},\dots \{al_m\sim ar_m\}\}$。

其中每一段都是连续的。

考虑用一个单调栈维护这些东西，可以先插入 $-\inf$。

设目前栈顶为 $l,r$，上一个为 $l',r'$，目前插入为 $a$。

考虑 $d=r-l'-1$，如果把 $l,r$ 全部 $-d$，$a\leftarrow a+d(r-l+1)$，此时 $a$ 还是 $\le r$，那么就合并 $[l,r]$ 和 $[l',r']$，变成 $[l',r'-d]$。

否则我们就先将 $[l,r]$ 全部删掉一个最小的数 $d$，使得 $d(r-l+1)+a>r-d$，然后找到 $[l,r]$ 一个后缀 $+1$ 使得仍然合法，记得去掉贡献。

时间复杂度线性。

其实可以让 $a_i\leftarrow a_i-i$，变成维护相等连续段，更好写，但我是奶龙。

:::success[code]
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=1e6+7;
int n;
int a[N];
int al[N],ar[N],top;
inline void solve()
{
	int ans=0;
	cin>>n;
	for(int i=1;i<=n;i++)
	{
		cin>>a[i];
	}
	
	al[top=1]=-1e18;
	ar[1]=-1e18;
	for(int i=1;i<=n;i++)
	{
//		if(a[i]<=ar[top])
//		{
//			cout<<ar[top]<<' '<<a[i]<<'\n';
//		}
		while(a[i]<=ar[top])
		{
			int len=ar[top]-al[top]+1;
			int d=(ar[top]-a[i])/(len+1)+1;
			if(al[top]-d<=ar[top-1])
			{
				int c=al[top]-ar[top-1]-1;
				ans+=len*(len+1)/2*c;
				int lp=ar[top];top--;
				ar[top]=lp-c;
				a[i]+=c*len;
			}
			else
			{
				a[i]+=d*len;
				ans+=len*(len+1)/2*d;
				al[top]-=d;
				ar[top]-=d;
				if(ar[top]+1<a[i]-1)
				{
					a[i]-=len;
					ans-=len*(len+1)/2;
					al[top]++,ar[top]++;
					int lim=ar[top]-a[i]+1;
					a[i]+=lim;
					top++;
					al[top]=al[top-1];
					ar[top]=ar[top-1];
					al[top-1]--;
					ar[top-1]=al[top-1]+lim-1;
					al[top]=ar[top-1]+2;
					ans+=(len-lim+1+len)*lim/2;
				}
				break;
			}
		}
		if(a[i]==ar[top]+1)
			ar[top]=a[i];
		else
		{
			top++;
			ar[top]=al[top]=a[i];
		}
//		cout<<i<<' '<<ans<<"-->\n";
//		for(int j=1;j<=top;j++)
//		{
//			cout<<al[j]<<' '<<ar[j]<<'\n';
//		}
//		cout<<"================\n\n";
	}
	cout<<ans<<'\n';
}
signed main()
{
	ios::sync_with_stdio(0);
	cin.tie(0),cout.tie(0);
	int T;cin>>T;
	while(T--)solve();
}
```
:::

---

### 题解 7：题解：AT_abc459_f [ABC459F] -1, +1

- 作者：Qiuliyang（UID 1303297）
- 发布时间：2026-05-26 14:03
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/bp1c4lh0

# 题解：AT_abc459_f [ABC459F] -1, +1
是一道好题。

题解区其他 dalao 的题解都把算法和答案讲的很清楚了，但是本蒟蒻知道这么做却不理解为什么啊？

所以本文主要侧重算法的最优性以及必要性证明。
## 思路

首先我们考虑化不等为等。$a_i \gets a_i-i$。

这样单调增的限制就变成了单调不减。

于是我们可以把序列刻画为块状的，每块的内的值相等，且块与块之间的值单调递增。

接着，我们发现题目给的操作满足“单向性”，即可以看作每次操作都往右边“流动” $1$。

这里，我们更改一下块的定义，我们把一个块的权值定义为块内的平均值（向下取整）。我们也不要求块中的值都相等。

我们先说算法，再讲最优性。

关注到块之间权值的单调性，考虑使用单调栈。

对于每个块，我们维护块内总和 $sum$ 和块的大小 $cnt$。

我们从后往前维护这个插入的过程。很明显，每次初始计划插入的就是 $\{a_i,1\}$。

而在插入过程中，只要当前要插入的块的权值大于等于栈顶的块，就弹出栈顶并合并两个块，直到当前块的权值小于栈顶块的权值。

我们来简单证明一下这个的最优性。

简单证明一下，就是每个块内的个数越小越好，这样就不用“流动”这么远，也就是能分块就分块。而合并的必要性可以根据鸽巢原理证明，若不合并则必定不满足题目要求。

而每个块内的构造让每个值都尽可能相等时最优的。

也就是形如 $\lfloor\frac{sum}{cnt}\rfloor,\cdots,\lfloor\frac{sum}{cnt}\rfloor,\lceil\frac{sum}{cnt}\rceil,\cdots,\lceil\frac{sum}{cnt}\rceil$。

我们再简单证明一下，根据上文的必要性证明，块内的趋势是左边大右边小的，而且左边一定是有值要“流动”到右边的，所以让左边更小，右边更大虽然也有可能成立，但肯定更劣。

于是我们就可以根据这个构造出答案序列了。

最后，答案就是 $\sum\limits_{i=1}^nprea_i-preb_i$。其中 $prea$ 表示原序列的前缀和，$pre_b$ 表示答案序列的前缀和。

## AC code
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
int t,n,a[200005],b[200005],pre_a[200005],pre_b[200005],ans;
struct block{
	int sum,cnt;
};
bool operator <= (const block &x,const block &y)
{
	return x.sum/x.cnt <= y.sum/y.cnt;
}
block operator + (const block &x,const block &y)
{
	return {x.sum+y.sum,x.cnt+y.cnt};
}
stack<block> sta;
signed main()
{
	cin >> t;
	while(t--)
	{
		ans = 0;
		cin >> n;
		for(int i = 1; i <= n; i++)
		{
			cin >> a[i];
			a[i] -= i;
			pre_a[i] = pre_a[i-1] + a[i];
//			cout << a[i] << " ";
		}
//		cout << endl;
		for(int i = n; i >= 1; i--)
		{
//			cout << i << endl;
			block now = {a[i],1};
			while(sta.size() && sta.top() <= now)
			{
				now = now+sta.top();
				sta.pop();
			}
			sta.push(now);
		}
//		cout << "ok\n";
		int l = 1;
		while(sta.size())
		{
			block now = sta.top();
//			cout << now.sum << " " << now.cnt << endl;
			sta.pop();
			for(int i = l; i < l+now.cnt; i++)
			{
				b[i] = floor(1.0*now.sum/now.cnt);
			}
			now.sum -= now.cnt*floor(1.0*now.sum/now.cnt);
			for(int i = l+now.cnt-1; now.sum; i--)
			{
				b[i]++;
				now.sum--;
			}
			l += now.cnt;
		}
		for(int i = 1; i <= n; i++)
		{
//			cout << b[i] << " ";
			pre_b[i] = pre_b[i-1] + b[i];
			ans += pre_a[i] - pre_b[i];
		}
//		cout << endl;
		cout << ans << endl;
	}
	return 0;
}
```

---

### 题解 8：题解：AT_abc459_f [ABC459F] -1, +1

- 作者：jackzhangcn2013（UID 1059739）
- 发布时间：2026-05-25 23:15
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/7f6giwgi

# 解法

我们先把严格递增这个条件转换非降。

把每个 $A_i$ 减去 $i$，这样原来严格递增的一定非降，现在非降的一定递增。

不过为了没有负数，我们还可以再加上 $n$。

转换后，移动还是与原来一样，从左到右。

在前缀和数组上考虑，如果将 $a_i$ 移动到 $a_{i+1}$，那么就相当于将 $s_i -1$，所以对于每个 $i$ 现在的 $s_i$ 一定不大于原来的 $s_i$。

那么反过来，对于一个新的非降序列 $B$，总操作数就是对于每个 $i$，$A$ 与 $B$ 前缀值的差之和。

这样我们就相当于要求一个非降序列 $B$，使其与 $A$ 每个前缀值的差之和最小。

考虑将原数组分成多个块，每个块的平均值严格递增，这样我们可以通过将块分配为若干向下取整平均数和若干向上取整平均数使得块非降。

会不会造成 $s_i$ 大于原来的 $s_i$？

不会，因为只有在这一块的平均值小于等于上一块的平均值时，我们才需要合并这两块，而这样一定是从左往右补的。

接下来只需要把块存进单调栈，按上面的方法合并即可，合并完后按块的总和除以向下取整平均数的余数来分配向下取整平均数和向上取整平均数即可。最后答案就是分配完的数组与 $A$ 每个前缀值的差之和。

# 代码

```cpp
#include <bits/stdc++.h>
#define int long long
const int N = 2e5 + 5;
const int Mod = 1e9 + 7;
using namespace std;
using PII = pair<int, int>;
int T, n;
int a[N], b[N];
int get(PII t)
{
    return t.first / t.second;
}
void solve()
{
    cin >> n;
    for (int i = 1; i <= n; i++)
    {
        cin >> a[i];
        a[i] += n - i;
    }
    deque<PII> stk;
    for (int i = 1; i <= n; i++)
    {
        PII t = {a[i], 1};
        while (!stk.empty() && get(stk.back()) >= get(t))
        {
            auto [s, c] = stk.back();
            stk.pop_back();
            t.first += s, t.second += c;
        }
        stk.push_back(t);
    }
    int pos = 1;
    while (!stk.empty())
    {
        auto [s, c] = stk.front();
        stk.pop_front();
        int t = s % c;
        for (int i = 1; i <= c - t; i++)
        {
            b[pos] = s / c;
            pos++;
        }
        for (int i = 1; i <= t; i++)
        {
            b[pos] = s / c + 1;
            pos++;
        }
    }
    int s1 = 0, s2 = 0, ans = 0;
    for (int i = 1; i <= n; i++)
    {
        s1 += a[i];
        s2 += b[i];
        ans += s1 - s2;
    }
    cout << ans << endl;
}
signed main()
{
    cin >> T;
    while (T--)
    {
        solve();
    }
    return 0;
}
```

---

### 题解 9：题解：AT_abc459_f [ABC459F] -1, +1

- 作者：wayneoi（UID 1008686）
- 发布时间：2026-05-25 13:34
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/jfkuhhen

题目概述：可以执行操作，求将序列变成严格单调递增序列的最小操作次数，这是比较典型的线段合并求解最小代价。

让数组减去下标，则严格递增条件转化为每一项大于等于前一项，即该数组是非递减序列。

原操作等价于：把数值从左向右移动一位，代价为一，最小操作次数就等价于让该数组变成非递减序列的最小代价，且代价计算方式为后缀加权和。

然后就是合并线段的模板。从左到右扫描，若当前线段不满足非递减，则合并前一段，最后得到分段常数的最优非递减序列，按权重计算总代价。

代码如下：

```cpp
#include <bits/stdc++.h>
#define int long long
#define x first
#define y second
using namespace std;
typedef pair<int, int> PII;
const int N = 2e5 + 5;
inline int floor(int a, int b){
    return a / b - ((a % b != 0) && (a < 0));
}
inline int ceil(int a, int b){
    return (a > 0) ? ((a + b - 1) / b) : (a / b);
}
int t, n, ans, a[N];
vector<int> b;
deque<PII> dq;
inline void solve(){
    b.clear();
    ans = 0;
    dq.clear();
    cin >> n;
    for(int i = 0; i < n; i++){
        cin >> a[i];
        a[i] -= i;
    }
    for(int i = 0; i < n; i++){
        PII k = {1, a[i]};
        while(!dq.empty()){
            if(ceil(dq.back().y, dq.back().x) <= floor(k.y, k.x)) break;
            k.x += dq.back().x, k.y += dq.back().y;
            dq.pop_back();
        }
        dq.push_back(k);
    }
    for(auto it : dq){
        for(int i = 0; i < it.x; i++) b.push_back(floor(it.y + i, it.x));
    }
    for(int i = 0; i < n; i++) ans += (n - 1 - i) * (a[i] - b[i]);
    cout << ans << '\n';
}
signed main(){
    ios::sync_with_stdio(0);
    cin.tie(0), cout.tie(0);
    cin >> t;
    while(t--) solve();
    return 0;
}
```

---

### 题解 10：题解：AT_abc459_f [ABC459F] -1, +1

- 作者：_YaIkGl_（UID 764442）
- 发布时间：2026-05-26 12:56
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/y35rnldc

## 题目大意

你可以把 $a_i$ 减一，$a_{i+1}$ 加一，使得 $a$ 严格递增，求最小操作次数。

## 思路

首先这个严格递增让人很难受，考虑设 $b_i=a_i-i$，此时明显操作是等价的，而最后要求 $b$ 不下降。

此时仍然不好做，我们可以做一个前缀和 $sum_i=\sum_{j=1}^{i}b_i$。由于 $b_i$ 减一，$b_{i+1}$ 加一，所以容易证明，对 $i$ 做一次操作对应到 $sum$ 上，就是让 $sum_i$ 减一。

接下来，由于要单调不下降，对于任意 $1\le i<n$，都要满足：

$$b_i\le b_{i+1}$$

即

$$sum_i-sum_{i-1}\le sum_{i+1}-sum_i$$

$$2sum_i\le sum_{i+1}+sum_{i-1}$$

所以问题转化为：

1. 每次可以使 $sum_i$ 减一。
2. 最后 $2sum_i\le sum_{i+1}+sum_{i-1}$

这时我们可以把 $sum_i$ 对应到坐标系上，可以发现，我们最后会使 $sum$ 的图像变为一个下凸壳。记 $sum$ 操作完后为 $sum'$，为了使答案尽可能小，我们要让 $\sum sum'$ 尽可能大，这是不难发现，最优的时候 $sum'$ 的图像是一个下凸壳，且顶点都是 $sum$ 的图像上的点。

我们用一个栈维护凸壳上的顶点，然后计算这个凸壳和 $x$ 轴围成的面积，用 $sum$ 的和减去这个面积即为答案。

## 代码

```cpp
#include <bits/stdc++.h>
#define int long long
using namespace std;

const int N = 1e6 + 10, MOD = 998244353;
int T, n, a[N], sum[N], stk[N], top;

void solve() {
  cin >> n;
  __int128_t ans = 0;
  for(int i = 1; i <= n; i++) {
    cin >> a[i];
    a[i] -= i;
    sum[i] = sum[i - 1] + a[i];
    ans += sum[i];
  }
  top = 1;
  for(int i = 1; i <= n; i++) {
    while(top >= 2) {
      int x = stk[top - 1], y = stk[top];
      if((__int128_t)(sum[y] - sum[x]) * (i - y) >= (__int128_t)(sum[i] - sum[y]) * (y - x)) {
        top--;
      }
      else {
        break;
      }
    }
    stk[++top] = i;
  }
  for(int i = 1; i < top; i++) {
    int l = stk[i], r = stk[i + 1];
    int len = r - l, s = sum[r] - sum[l], x = s / len, y = s % len;
    if(y < 0) {
      y += len;
      x--;
    }
    int mul1 = len - y;
    if(mul1 > 0) {
      ans -= (sum[l] * 2 + (__int128_t)(x) * (mul1 + 1)) * mul1 / 2;
    }
    int mul2 = y;
    if(mul2 > 0) {
      ans -= (sum[l] * 2 + (__int128_t)(x) * mul1 * 2 + (__int128_t)(x + 1) * (mul2 + 1)) * mul2 / 2;
    }
  }
  cout << (long long)(ans) << "\n";
}

signed main() {

  ios::sync_with_stdio(0);
  cin.tie(0);
  cout.tie(0);
  
  cin >> T;
  while(T--) {
    solve();
  }

  return 0;
}
```

---

