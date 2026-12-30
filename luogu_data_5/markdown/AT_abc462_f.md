# AT_abc462_f [ABC462F] More ABC

- 难度：提高+/省选−（difficulty=5）
- 标签：动态规划 DP, 凸完全单调性（wqs 二分）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc462_f

## 题目描述

给定一个仅包含大写英文字母的字符串 $S$。

高桥的目标是：通过替换 $S$ 中若干个字符，将 $S$ 中 $\texttt{ABC}$ 子串的出现次数**增加** $K$ 次。

判断这是否可行。如果可行，求出至少要替换多少字符。

有 $T$ 组测试数据，解决每一个。

:::info[什么是替换？]
替换 $S$ 中一个字符，即选择一个整数 $1 \le i \le |S|$，然后将 $S$ 的第 $i$ 个字符替换为任意一个**大写**英文字母。

这里，$|S|$ 为 $S$ 的长度。
:::
:::info[什么是子串？]
$S$ 的子串是通过删除 $S$ 开头或结尾若干的字符得到的字符串。

如果两个子串被取出的位置不同，则它们不同，尽管它们本质相同。
:::

## 输入格式

按照以下格式从标准输入读入：

> $T$  
> $\mathrm{case}_1$  
> $\mathrm{case}_2$  
> $\vdots$  
> $\mathrm{case}_T$


$\mathrm{case}_i$ 为第 $i$ 组测试数据。

每组测试数据的格式如下：

> $S$  
> $K$

## 输出格式

输出 $T$ 行。

第 $i$ 行 $(1 \le i \le T)$ 需要包含第 $i$ 组测试数据的答案。

对于每组测试数据，如果不能达成高桥的目标，输出 $-1$，否则输出最少替换次数。

## 样例

### 样例输入 #1

```text
5
ATCABC
1
ABABC
1
XABCYZ
1
ZZZZZ
1
ABCBABCAEFCABAABC
2
```

### 样例输出 #1

```text
1
-1
6
3
3
```

## 提示

### 样例 1 解释

对于第一组测试数据，给定的字符串 $S=\texttt{ATCABC}$ 有 $1$ 个 $\texttt{ABC}$ 子串。

将 $S$ 的第二个字符替换为 $\tt B$，得到 $S=\texttt{ABCABC}$，包含 $2$ 个 $\texttt{ABC}$ 子串。

所以，替换 $1$ 个字符会使得 $S$ 的 $\texttt{ABC}$ 子串数量增加 $1$，达成了目标。所以在第一行输出 $1$。

对于第二组测试数据，给定的字符串 $S=\texttt{ABABC}$ 有 $1$ 个 $\texttt{ABC}$ 子串。无论如何替换 $S$ 中的字符，都不能使得 $S$ 出现 $2$ 个 $\texttt{ABC}$ 子串。

所以，在第二行输出 $-1$。

对于第三组测试数据，给定的字符串 $S=\texttt{XABCYZ}$ 有 $1$ 个 $\texttt{ABC}$ 子串。

为了使得 $S$ 包含 $2$ 个 $\texttt{ABC}$ 子串，$S$ 中所有字符均需要被替换，得到 $S=\texttt{ABCABC}$。

所以，在第三行输出 $6$。

#### 数据范围

+ $1 \le T \le 10^5$
+ $S$ 的长度在 $[3,3 \times 10^5]$ 之间，只包含大写英文字母。
+ $1 \le K \le 10$
+ 输入中所有测试数据的 $S$ 的总长不超过 $3 \times 10^5$。
+ $T,K$ 为整数。

## 题解（共 16 篇，已抓取 16 篇）

### 题解 1：题解：AT_abc462_f [ABC462F] More ABC

- 作者：wrz_pussycat296（UID 1918972）
- 发布时间：2026-06-17 23:00
- 点赞：21
- 原文链接：https://www.luogu.com.cn/article/fnwv4g75

## 思路

这题一看就像个 dp。

设 $a_{i,j}$ 表示前 $i$ 个字符，添加了 $j$ 个 ABC。

初始时，添加了 $0$ 个的代价为 $0$，其余为正无穷。

我们从第三个字符开始转移（因为两个字符构不成 ABC），分两种情况，利用这一位和不利用。

不利用的话一般是 $a_{i,j}=a_{i-1,j}$，不过如果正好这三位就是 ABC，那么想当于前面的位数就要多添加一个，则 $a_{i,j}=a_{i-1,j+1}$。

设把这三位改成 ABC 需要改 $jl$ 次，利用的话就是 $a_{i,j}=a_{i-3,j-1}+jl$。

此时需要注意，如果你把这三位改成了 ABC 却破坏了一个 ABC，那么需要 $a_{i,j}=a_{i-3,j}+jl$。

## 代码

```cpp
#include<bits/stdc++.h>
using namespace std;
int T,n,a[300005][15];
string s;
int main(){
    cin>>T;
    while(T--){
        cin>>s>>n;
        for(int i=0;i<=s.size();i++){
            for(int j=1;j<=n+3;j++){
                a[i][j]=1e9;
            }
        }
        for(int i=3;i<=s.size();i++){
            int jl=3,d=0;
            if(s[i-1]=='C')jl--;
            if(s[i-2]=='B')jl--;
            if(s[i-3]=='A')jl--;
            if(s[i-2]=='C'&&s[i-3]=='B'&&s[i-4]=='A')d=1;
            if(s[i-3]=='C'&&s[i-4]=='B'&&s[i-5]=='A')d=1;
            for(int j=1;j<=n;j++){
                a[i][j]=a[i-1][j+(3-jl)/3];
                a[i][j]=min(a[i][j],a[i-3][j-1+(3-jl)/3+d]+jl);
            }
        }
        if(a[s.size()][n]==1e9)cout<<"-1\n";
        else cout<<a[s.size()][n]<<'\n';
    }
}
```

[AC 记录](https://atcoder.jp/contests/abc462/submissions/76750572)

---

### 题解 2：AT_abc462_f  题解

- 作者：Moya_Rao（UID 814130）
- 发布时间：2026-06-17 21:26
- 点赞：14
- 原文链接：https://www.luogu.com.cn/article/s9hqjcda

居然……都拖到周三了还有题解给我写？

那我也是必须来写一篇好吧。凑齐嘛，D 和 E 我都写了 /kel。

所以如果管理大大看到这里真的可以麻烦给我过一下嘛 qwq 真的写的很用心啊，我实在不想每周都因为写的晚一些而被“与题解区解法大量重复”被打回啊 /ll。真的求求了喵。

---

这么难搞的东西，贪心之类的被否，考虑 DP。

DP 的状态定义显然需要有和 $k$ 挂钩的设计，但范围一定是 $0 \sim k$ 吗？未必，分上下界考虑：

- 上界：上界可以卡死到 $k$，如果中途超过了 $k$，说明前面构造数量过多，后面还需要毁掉一些现有的，这绝对不会优于最开始就别构造那么多。
- 下界：下界是可能低于 $0$ 的，但可以取一个相对安全的下界，比如 $-k$。

注意，当下界取到负数时，DP 状态设计需要偏移量，因为不存在负数下标。

但是只定义 $dp_{i,j}$ 表示当前考虑了前 $i$ 个字符且净贡献 $j$ 个 `ABC` 是显然不够的，因为还需要考虑当前前缀情况，这样才能有效统计新增的 `ABC` 个数。

那好办，只需要分三类：

- $s=0$：当前后缀不是有用前缀。
- $s=1$：当前后缀为 `A`。
- $s=2$：当前后缀为 `AB`。

改进状态，$dp_{i,j,s}$ 表示当前考虑了前 $i$ 个字符、净贡献 $j$ 个 `ABC` 且当前后缀状态为 $s$ 时修改的最少字符个数。

初值 $dp_{0,0,0} = 0$ 其余为 $\inf$，最终答案就是 $\min dp_{n,k,i}$。

空间不小，可以滚动数组优化一下变为 $dp_{j,s}$。

知晓了状态定义，转移就很简单啦。对于第 $i$ 个字符的状态，只需考虑以下几种情况：

- `A`。
- `B`。
- `C`。
- 其他大写字母。

所有非 `A`、`B`、`C` 的大写字母在此处效果相同，所以完全可以合并为一类。

替换代价是简单的，用原来字符串中的字符值与当前需要替换为的字符值比对一下即可。不同的话代价就是 $1$，相同的话代价就是 $0$。

接着根据上一次的状态 $s$ 与当前轮挑选的字母决定当前轮状态 $s'$：

- 当前挑选 `A`：不论 $s$ 值如何都一定是 $s' = 1$。
- 当前挑选 `B`：若 $s$ 值为 $1$ 则 $s' = 2$，否则 $s' = 0$。
- 当前挑选 `C`：若 $s$ 值为 $2$ 则新增一个 `ABC` 数量且 $s' = 0$，否则 $s' = 0$。
- 当前挑选其他大写字母：不论 $s$ 值如何都一定是 $s' = 0$。

转移就非常简单啦！但是这里需要注意一个情况，就是是否破坏原先已有 `ABC` 的情况，这个好办，如果遍历到 $i$ 时满足 $s_{i-2} s_{i-1} s_i$ 恰好形成 `ABC`，则看作破坏一个 `ABC`。

你可能就要问了，如果我 $s_{i-2} s_{i-1} s_i$ 都没改，那这个 `ABC` 也没被破坏啊！说的没错，但是这种情况也会被视作新增一个 `ABC`，破坏又新增等价于没变，所以是不影响答案哒。

最后就做完了，时间复杂度是 $O(nk)$，有巨大的 $C = 2 \times 3 \times 4 = 24$ 常数。不过也没任何问题就是啦！

对于实现有不懂的地方，可以看看代码喵 qwq。

::::success[code && [submission](https://atcoder.jp/contests/abc462/submissions/76691612)]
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
const int N = 3e5+5;
const int INF = 0x3f3f3f3f;
int T,n,k,a[N];
int dp[25][5],f[25][5],Ans;
string str;
int read(){
    int su=0,pp=1;char ch=getchar();
    while(ch<'0'||ch>'9'){if(ch=='-')pp=-1;ch=getchar();}
    while(ch>='0'&&ch<='9'){su=su*10+ch-'0';ch=getchar();}
    return su*pp;
}
void init_(){
    for(int i=3;i<=n;i++)
        a[i]=(str[i]=='C'&&str[i-1]=='B'&&str[i-2]=='A');
    for(int i=0;i<=2*k;i++)
        for(int x=0;x<4;x++)dp[i][x]=INF;
    dp[k][0]=0;return;
}
void swap_dpf(){
    for(int i=0;i<=2*k;i++)
        for(int x=0;x<4;x++)
            f[i][x]=dp[i][x],dp[i][x]=INF;
    return;
}
void upd(int &x,int y){x=min(x,y);return;}
int main(){
    T=read();
    while(T--){
        cin>>str;k=read();
        n=str.size(),str=" "+str;
        init_();
        for(int i=1;i<=n;i++){
            swap_dpf();
            for(int j=0;j<=2*k;j++)
                for(int s=0;s<3;s++){
                    int now=f[j][s];
                    if(now>=INF)continue;
                    for(int t=0;t<4;t++){
                        int nxt=0,ad=0;
                        if(t==0)nxt=1;
                        else if(t==1)nxt=(s==1?2:0);
                        else if(t==2)ad=(s==2),nxt=0;
                        else nxt=0;
                        int cst=0;
                        if(t<3)cst=(str[i]!=(char)(t+'A'));
                        else cst=!(str[i]!='A'&&str[i]!='B'&&str[i]!='B');
                        int nj=j+ad-a[i];
                        if(nj<0||nj>2*k)continue;
                        upd(dp[nj][nxt],f[j][s]+cst);
                    }
                }
        }
        Ans=INF;
        for(int i=0;i<3;i++)upd(Ans,dp[2*k][i]);
        if(Ans>=INF)cout<<"-1\n";
        else cout<<Ans<<"\n";
    }
    return 0;
}
```
::::

如果本篇题解对你有帮助的话，麻烦你点一个小小的赞，真是太感谢啦！

---

### 题解 3：题解：AT_abc462_f [ABC462F] More ABC

- 作者：New_Void（UID 1048576）
- 发布时间：2026-07-06 14:25
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/7frvurf1

## [AT_abc462_f [ABC462F] More ABC](https://www.luogu.com.cn/problem/AT_abc462_f)

### 前言

由于作者太笨，理解不了小常数做法，所以只能堆常数做出最直观的做法。

### 思路

首先贪心似乎是不可做的，所以我们考虑 dp，我们先设一个朴素的 $dp_{i,j}$ 表示处理了前 $i$ 个增加了 $j$ 个的最少修改数，之后我们发现我们这一个修改成什么能增加的 ```ABC``` 数量是取决于前面两个数的，所以我们不妨暴力设 $dp_{i,j,a,b}$ 表示处理了前 $i$ 个增加了 $j$ 个，第 $i$ 个是 $a$，第 $i-1$ 个是 $b$ 的最小替换数。我们这里把 ```A``` 表示为 $0$，```B``` 表示为 $1$，```C``` 表示为 $2$，其他字符表示为 $3$。

然后转移是简单的：

考虑我们修改后的三个字符，此处循环即可，是否构成 ```ABC```，以及看修改前，即原串的三个字符是否构成 ```ABC```，那么增加的 ```ABC``` 数量就是修改后的减去修改前的，再次我们记这个差值为 $d$。

转移就是 $dp_{i,j+d,a,b}=dp_{i-1,j,b,c}+\text{cost}$ 其中 $c$ 表示第 $i-2$ 个修改后的字符是什么，$cost$ 表示当前修改的第 $i$ 个是否与原串一致，一致的话就不做贡献为 $0$，不一致就是 $1$。然后 $dp_{i,j+d,a,b}$ 对每次转移取 ```min```。

滚动数组可以压掉第一维，因为 $dp_i$ 只由 $dp_{i-1}$ 转移过来。

### Code

```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long
#define pb(x) push_back(x)
#define mp(x,y) make_pair(x,y)
#define lowbit(x) (x&(-x))
#define ls (u<<1)
#define rs (u<<1|1)
#define pii pair<int,int>
#define all(v) v.begin(),v.end()
int read(){
    int k=0,f=1;
    char c=getchar();
    while(c<'0' || c>'9'){
        if(c=='-') f=-1;
        c=getchar();
    }
    while(c>='0'&&c<='9') k=k*10+c-'0',c=getchar();
    return k*f;
}
void write(int x){
    if(x<0) putchar('-'),x=-x;
    if(x<10) putchar(x+'0');
    else write(x/10),putchar(x%10+'0');
}
const int N=3e5+10;
const int inf=1e9;
int dp[2][25][4][4];
inline int get(char s){
    if (s=='A') return 0;
    if (s=='B') return 1;
    if (s=='C') return 2;
    return 3;
}
inline void init(int now){
    for (int j=0;j<22;j++){
        for (int a=0;a<4;a++){
            for (int b=0;b<4;b++){
                dp[now][j][a][b]=inf;
            }
        }
    }
}
void solve(){
    string s;cin>>s;
    int n=s.size();
    s=' '+s;
    int k=read();
    memset(dp,0x3f,sizeof(dp));
    for (int a=0;a<4;a++) dp[1][k][a][3]=(a!=get(s[1]));
    for (int a=0;a<4;a++){
        if (dp[1][k][a][3]>=inf) continue;
        for (int b=0;b<4;b++){
            dp[0][k][b][a]=min(dp[0][k][b][a],dp[1][k][a][3]+(b!=get(s[2])));
        }
    }
    for (int ii=3;ii<=n;ii++){
        int now=ii&1;
        int pre=now^1;
        init(now);
        for (int j=0;j<=2*k;j++){
            for (int a=0;a<4;a++){
                for (int b=0;b<4;b++){
                    if (dp[pre][j][a][b]>=inf) continue;
                    for (int c=0;c<4;c++){
                        int k1=0,k2=0;
                        if (s[ii]=='C' && s[ii-1]=='B' && s[ii-2]=='A') k1=1;
                        if (b==0 && a==1 && c==2) k2=1;
                        int p=(c!=get(s[ii]));
                        if (j+(k2-k1)>2*k || j+(k2-k1)<0) continue;
                        dp[now][j+(k2-k1)][c][a]=min(dp[now][j+(k2-k1)][c][a],dp[pre][j][a][b]+p);
                    }
                }
            }
        }
    }
    int ans=inf;
    for (int a=0;a<4;a++){
        for (int b=0;b<4;b++) ans=min(ans,dp[n&1][2*k][a][b]);
    }
    if (ans>=inf) cout<<-1<<'\n';
    else cout<<ans<<'\n';
}
signed main(){
    int T=read();
    while (T--) solve();
    return 0;
}
/*
设 dp_{i,j,c1,c2} 表示：
前 i 个增加了 j 个，第 i 个是 c1，第 i-1 个是 c2 的最小替换数
*/
```

---

### 题解 4：题解：AT_abc462_f [ABC462F] More ABC

- 作者：manboo（UID 1276888）
- 发布时间：2026-06-20 10:09
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/w0ixqylg

看到[这篇题解](https://www.luogu.com.cn/article/fnwv4g75)想到了更容易理解的做法，于是赶紧来补。

首先想到一个结论，对于一个长为 $n$ 的字符串，如果其最左边或最右边有若干个连续的 `ABC`，就不用替换他们了。因为一旦替换必然使 `ABC` 数量减一，但最多只能再加回来一个，还浪费了替换次数，因此没有必要。

设 $dp_{i,j}$ 表示前 $i$ 个字符，`ABC` 出现次数增加 $j$ 次的最少替换字符数，由于是求最小值，初值都设为一个极大值 $\infty$。

- 当我们不需要让 $i$ 位置构成新的 `ABC` 时，正常情况下应该有 $dp_{i,j}=dp_{i-1,j}$。

  但是，如果 $[i-2,i]$ 是 `ABC`，那么根据结论，自然是不动他们最好，此时 $dp_{i,j}=dp_{i-3,j}$。

- 当我们需要让 $i$ 位置构成新的 `ABC` 时，记录将 $[i-2,i]$ 变成 `ABC` 的最少替换次数 $need$，正常情况下应该有 $dp_{i,j}=dp_{i-3,j-1}+need$。

  但是，如果 $[i-2,i]$ 或者 $[i-3,i-1]$ 或者 $[i-4,i-2]$ 是 `ABC`，那么就需要破坏它（显然三者最多有一个是 `ABC`，因此最多破坏一个），此时 $dp_{i,j}=dp_{i-3,j}+need$。

  为什么 $[i-2,i]$ 是 `ABC` 时也是对的呢？因为 $need=0$ 了，也就是 $dp_{i,j}=dp_{i-3,j}$，和第一种情况一样了。

这样，第一维 $i$ 从 $3$ 枚举到 $n$（因为 $i=1$ 或 $i=2$ 时不可能增加 `ABC`，都是 $\infty$），第二维 $j$ 从 $1$ 枚举到 $k$，就有了极其简短的代码：

```c++
const int N = 300005, K = 15, inf = 1e9;
char s[N];
int n, k;
int dp[N][K];
inline void solve(){
	scanf("%s", s + 1);
	n = strlen(s + 1), k = read();
	for(int i = 0; i <= n; i++)
		for(int j = 1; j <= k; j++)
			dp[i][j] = inf;
	for(int i = 3; i <= n; i++){
		int need = 3;
		if(s[i - 2] == 'A') need--;
		if(s[i - 1] == 'B') need--;
		if(s[i] == 'C') need--;
		int flag = 0;
		if(!need) flag = 1;
		if(i > 3 && s[i - 3] == 'A' && s[i - 2] == 'B' && s[i - 1] == 'C') flag = 1;
		if(i > 4 && s[i - 4] == 'A' && s[i - 3] == 'B' && s[i - 2] == 'C') flag = 1;
		for(int j = 1; j <= k; j++)
			dp[i][j] = min((!need ? dp[i - 3][j] : dp[i - 1][j]), dp[i - 3][j - 1 + flag] + need);
	}
	if(dp[n][k] == inf) puts("-1");
	else print(dp[n][k]), putchar('\n');
}
signed main(){
	for(int T = read(); T; T--) solve();
	return 0;
}
```

相较于我所参考的大佬题解，这样不用担心 $k$ 从 $k+1$ 转移过来导致未知错误，也更容易理解（大佬的题解也很好！膜拜）。

---

### 题解 5：String Theocracy

- 作者：InfiniteRobin（UID 1068165）
- 发布时间：2026-06-16 16:54
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/mkvr6b9o

简单 DP。

先把无解判掉，也就是把所有位置都变成 ABC 都不够的。

设 $dp_{i, j}$ 为**只考虑字符串的前 $i$ 位**，ABC 的数量增加 $j$ 的答案。

转移的时候考虑是否要把当前的 $i,i-1,i-2$ 三个位置改成 ABC，记这样操作需要修改 $x$ 个位置，会破坏前面的 $y$ 个 ABC。

那么转移：

$$dp_{i, j} = dp_{i-3,j-1+y} +x $$

当然，如果你在这一位不修改：

- 如果这一位刚好是原有的一个 ABC 的结尾，不妨假设这个 ABC 在前面的修改中被破坏了（没被破坏的情况上一个转移讨论过了），那么有：
  $$dp_{i,j} = dp_{i-1,j+1}$$
- 否则：
  $$dp_{i,j} = dp_{i-1,j}$$

多种情况取 $\min$ 即可。

时间复杂度单测 $\mathcal{O}(|S|K)$。

----

:::success[[Code](https://www.bilibili.com/video/BV1We411W7t3/?spm_id_from=333.1387.homepage.video_card.click)]

```cpp line-numbers
#include<bits/stdc++.h>
using namespace std;
typedef long long ll;
const int N = 3e5 + 10;

int k, n, cnt;
int dp[N][15];
string s;
int f[N];

int main(){
    ios::sync_with_stdio(0);
    cin.tie(0);cout.tie(0);

    int t;
    cin >>t;
    while(t --){
        cin >>s;
        cin >>k;
        cnt = 0;
        n = s.size();
        for(int i = 0; i <= n; i ++){
            f[i] = 0;
            for(int j = 1; j <= k + 1; j ++) dp[i][j] = 1e9;
        }
        for(int i = 0; i < n - 2; i ++){
            if(s[i] == 'A' && s[i + 1] == 'B' && s[i + 2] == 'C'){
                cnt ++;
                f[i + 1] = f[i + 2] = f[i + 3] = cnt;
            }
        }
        if(n / 3 < cnt + k){
            cout <<"-1\n";
            continue;
        }
        dp[0][0] = 0;
        for(int i = 3; i <= n; i ++){
            for(int j = 1; j <= k; j ++){
                if(f[i] && s[i - 1] == 'C') dp[i][j] = dp[i - 1][j + 1];
                else dp[i][j] = dp[i - 1][j];
                int w = 0;
                if(f[i - 2]) w = 1;
                int res = 0;
                if(s[i - 3] != 'A') res ++;
                if(s[i - 2] != 'B') res ++;
                if(s[i - 1] != 'C') res ++;
                if(j - 1 + w >= 0) dp[i][j] = min(dp[i][j], dp[i - 3][j - 1 + w] + res);
            }
        }
        cout <<dp[n][k]<<"\n";
    }

    return 0;
}
```

:::

---

### 题解 6：题解：AT_abc462_f [ABC462F] More ABC

- 作者：是青白呀（UID 359270）
- 发布时间：2026-06-17 21:25
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/kk4a64f1

ABC 复健。

$\texttt{ABC}$ 子串显然不可能重叠出现。于是原问题等价于把原串中若干个连续的三个字母刷成 $\texttt{ABC}$，且不重叠刷，使得最终的串中 $\texttt{ABC}$ 的数量增加 $k$。需要解决的主要问题是新刷的 $\texttt{ABC}$ 可能将原有的覆盖掉，导致原有 $\texttt{ABC}$ 数量减少的情况。

于是可以预处理 $id_i$ 表示原串第 $i$ 个字母是否是原有的 $\texttt{ABC}$ 的一部分。如果不是，则 $id_i=0$；如果是，$id_i$ 表示它是第几个 $\texttt{ABC}$。

然后考虑 dp。设 $f_{i,j,0/1}$ 表示考虑到第 $j$ 个字母，当前总共新增了 $i$ 个子串，且第 $j$ 个字母是否满足：在原串中属于某个 $\texttt{ABC}$ 的一部分，且这个 $\texttt{ABC}$ 被新刷的串破坏掉了。 

转移有以下几类。

- 第 $j$ 个字母不被刷。
  - 若此处和 $j-1$ 属于原串中的同一个 $\texttt{ABC}$，那么破坏状态可以延续。$f_{i,j,0}\gets f_{i,j-1,0}$，$f_{i,j,1}\gets f_{i,j-1,1}$。
  - 否则，第 $j$ 个字母处不能出现状态 1。$f_{i,j,0}\gets \min(f_{i,j-1,0},f_{i,j-1,1})$。
- 以第 $j$ 个字母为结尾，在 $j-2\sim j$ 处刷上 $\texttt{ABC}$。设此种覆盖需要替换的字母数为 $v$。
  - 若三个位置的 $id$ 均为 $0$，直接覆盖即可。$f_{i,j,0}\gets \min(f_{i-1,j-3,0},f_{i-1,j-3,1})+v)$。
  - 若 $id_j=0$ 而 $id_{j-2}\neq 0$，则若 $j-3$ 处对应的原串 $\texttt{ABC}$ 先前已被破坏，则此处不需要扣减被破坏的 $1$；否则需要扣减被原串破坏的 $1$。$f_{i,j,0}\gets \min(f_{i,j-3,0},f_{i-1,j-3,1})+v)$。
  - 若 $id_j\neq 0$ 而 $id_{j-2}=0$，则 $j$ 处对应的原串 $\texttt{ABC}$ 必定被破坏，需要扣减。$f_{i,j,1}\gets \min(f_{i,j-3,0},f_{i,j-3,1})+v)$。
  - 若 $id_j\neq 0,id_{j-2}\neq 0,id_j\neq id_{j-2}$，此时涉及到前后两个原串的 $\texttt{ABC}$，分析与上述类似。$f_{i,j,1}\gets \min(f_{i+1,j-3,0},f_{i,j-3,1})+v)$。
  - 若 $id_j\neq 0,id_{j-2}\neq 0,id_j=id_{j-2}$，则此时没有覆盖必要。

时间复杂度 $O(\sum|S|k)$。

```cpp
#include<bits/stdc++.h>
#define rep(i,j,k) for(int i=j;i<=k;i++)
#define repp(i,j,k) for(int i=j;i>=k;i--)
#define ls(x) (x<<1)
#define rs(x) ((x<<1)|1)
#define mp make_pair
#define sec second
#define fir first
#define pii pair<int,int>
#define lowbit(i) i&-i
#define qingbai qwq
using namespace std;
typedef long long ll;
typedef unsigned long long ull;
const int N=3e5+5,M=2e6+5,S=(1<<15)+5,inf=1e9+7,mo=1e9+7;
const double eps=1e-8;
void read(int &p){
	int x=0,w=1;
	char ch=0;
	while(!isdigit(ch)){
		if(ch=='-')w=-1;
		ch=getchar();
	}
	while(isdigit(ch)){
		x=(x<<1)+(x<<3)+ch-'0';
		ch=getchar();
	}
	p=x*w;
}
int T;
int n,k,id[N],f[13][N][2];
string s;
int calc(int p){
    return (s[p-1]!='A')+(s[p]!='B')+(s[p+1]!='C');
}
void solve(){
    cin>>s,n=s.size(),read(k);
    int cnt=0;
    rep(i,1,n)
        id[i]=0;
    rep(i,3,n)
        if(s[i-3]=='A'&&s[i-2]=='B'&&s[i-1]=='C')id[i-2]=id[i-1]=id[i]=++cnt;
    rep(i,0,k+1){
        rep(j,0,n)
            f[i][j][0]=f[i][j][1]=inf;
    }
    f[0][0][0]=0;
    rep(j,1,n){
        rep(i,0,k){
            if(id[j]&&id[j]==id[j-1])f[i][j][1]=min(f[i][j][1],f[i][j-1][1]),f[i][j][0]=min(f[i][j][0],f[i][j-1][0]);
            else f[i][j][0]=min({f[i][j][0],f[i][j-1][0],f[i][j-1][1]});
            if(j<=2)continue;
            int nwv=calc(j-2);
            if((!id[j-2])&&(!id[j]))f[i][j][0]=min(min(i?f[i-1][j-3][0]:inf,i?f[i-1][j-3][1]:inf)+nwv,f[i][j][0]);
            else if((!id[j])&&id[j-2])f[i][j][0]=min(min(f[i][j-3][0],i?f[i-1][j-3][1]:inf)+nwv,f[i][j][0]);
            else if((!id[j-2])&&id[j])f[i][j][1]=min(min(f[i][j-3][0],f[i][j-3][1])+nwv,f[i][j][1]);
            else if(id[j]&&id[j-2]&&id[j]!=id[j-2])f[i][j][1]=min(min(f[i+1][j-3][0],f[i][j-3][1])+nwv,f[i][j][1]);
        }
    }
    int ans=min(f[k][n][0],f[k][n][1]);
    if(ans>n)puts("-1");
    else printf("%d\n",ans);
}
signed main(){
    read(T);
    while(T--)
        solve();
    return 0;
}
```

---

### 题解 7：题解：AT_abc462_f [ABC462F] More ABC

- 作者：my_dream666（UID 1636464）
- 发布时间：2026-06-21 11:54
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/epsk59si

## 前言


[洛谷题目传送门](https://www.luogu.com.cn/problem/AT_abc462_f)。

[AtCoder 题目传送门](https://atcoder.jp/contests/abc462/tasks/abc462_f)。

## 题意简述

一个长度为 $n$ 的只含大写字母的字符串 $S$，问最少替换多少个字符，使得子段 $\texttt{ABC}$ 的数量增加 $k$。

$3\le n\le 3\times 10^5$，$1\le k \le 10$。

## 做法

令原来合法子段总数为 $cnt$，赛时想到了令 $f_{i,j}$ 为前 $i$ 个，共有 $cnt+j$ 个合法字串的方案数，但是不会转移，因为 $j$ 在这种设法下可以为负数。

正确的设法是：令前 $i$ 个的合法子段的总数为 $cnt_i$，$f_{i,j}$ 为前 $i$ 个，共有 $cnt_i+j$ 个合法字串的方案数。

这样就不会出现负数的情况，因为如果比原来还少，那么一定不优。

为了方便转移，再令：
$$
a_{i}=[s_i=\texttt{C}]+[s_{i-1}=\texttt{B}]+[s_{i-2}=\texttt{A}]
$$

$$
b_i=
\begin{cases}
    1&\{s_{i-2},s_{i-1},s_i\}=\texttt{ABC}\\
    0&\{s_{i-2},s_{i-1},s_i\}\neq\texttt{ABC}
\end{cases}
$$

$$
c_i=
\begin{cases}
    1&b_i\lor b_{i-1}\lor b_{i-2}\\
    0&\text{otherwise}
\end{cases}
$$
  
转移是：
  
- $s_{i-2},s_{i-1},s_{i}$ 不构成 $\texttt{ABC}$，那么从 $f_i$ 转移过来，具体地：
  
  $$
  f_{i,j}\gets f_{i-1,j+b_i}
  $$

  因为如果 $s_{i-2},s_{i-1},s_i$ 原来构成了 $\texttt{ABC}$，这样就会破坏原来的一个，所以需要由的 $j+1$ 转移过来。
  
- $s_{i-2},s_{i-1},s_{i}$ 构成 $\texttt{ABC}$，那么由 $f_{i-3}$ 转移过来，具体地：
  
  $$
  f_{i,j}\gets f_{i-3,j-1+c_i}+a_i
  $$

  $-1,+a_i$ 意义显然，$+c_i$ 是因为如果这三个构成了 $\texttt{ABC}$，那么可能会破坏掉原有的，所以转移时要加上。

:::info[code]
```cpp
#include<cstdio>
#include<cstring>
#include<algorithm>
using namespace std;
const int N=3e5+10;

char s[N];
int f[N][11];
int a[N],b[N],c[N];

void read(){}

template <typename T,typename ...Args>
void read(T &x,Args &...args)
{
    x=0;
    char ch=getchar();
    while(ch<'0'||ch>'9') ch=getchar();
    while(ch>='0'&&ch<='9')
    {
        x=x*10+ch-'0';
        ch=getchar();
    }
    read(args...);
}

void solve()
{
    int n,k;
    scanf("%s",s+1);
    n=strlen(s+1);
    read(k);
    for(int i=1;i<=n;i++) a[i]=b[i]=c[i]=0;
    for(int i=3;i<=n;i++)
    {
        a[i]+=(s[i]!='C');
        a[i]+=(s[i-1]!='B');
        a[i]+=(s[i-2]!='A');
        if(!a[i])
        {
            b[i]=1;
            for(int j=0;j<=2;j++) c[i+j]++;
        } 
    }
    for(int i=0;i<=n;i++)
        for(int j=0;j<=k;j++)
            f[i][j]=N;
    f[0][0]=0;
    for(int i=1;i<=n;i++)
    {
        for(int j=0;j<=k;j++)
        {
            if(j+b[i]<=k) f[i][j]=min(f[i][j],f[i-1][j+b[i]]);
            if(i>=3&&j-1+c[i]>=0) f[i][j]=min(f[i][j],f[i-3][j-1+c[i]]+a[i]);
        }
    }
    if(f[n][k]==N) puts("-1");
    else printf("%d\n",f[n][k]);
}

int main()
{
    int t;
    read(t);
    while(t)
    {
        solve();
        t--;
    }
    return 0;
}

/*
g++ 1634.cpp -o 1634 -O2 -Wall -std=c++14
*/
```
:::

## 后记

参考资料：

[F - More ABC Editorial by en_translator](https://atcoder.jp/contests/abc462/editorial/21467)。

---

### 题解 8：abc462_f

- 作者：__Eureka__（UID 2081074）
- 发布时间：2026-06-18 14:01
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/q72h48us

[F - More ABC](https://atcoder.jp/contests/abc462/tasks/abc462_f)

# Solution

~~我请大家吃进口热带木源纤维。~~

题目要求 `ABC` 出现次数增加 $k$ 次。

贪心和二分好像都不是很好做，且他的规则十分复杂，遂考虑 DP。

要 DP 的话，根据经验我们可以得到一个模糊的状态，$dp_{i, j, k}$ 表示目前只考虑了 前 $i$ 位的替换，替换后整个字符串中的 `ABC` 数量与原数组中的数量的差为 $j$，$k$ 是一些有关 $[1, i]$ 后缀的状态的限定。

我们可以发现一个关于 $j$ 性质。

> 对于任意 $i, k$，有用的 $j$ 一定大于等于 $-1$。

考虑反证，如果 $j < -1$，则一定可以用原串替代。这里需要留一个 $-1$ 是因为有时需要通过破环原串中的一个 `ABC` 来得到 $2$ 个 `ABC`（如 `XABCYZ 1`），但不可能得到 $3$ 个。

又因为 $K \le 10$，所以现在的时间复杂度是对的，只需要考虑 $k$ 的具体限定了。

首先我们可以知道最基本地需要记录末尾为 `XXA`，`XAB`，`XXX` 的情况，而在当 $i$ 处于原串中的一个 `ABC` 中时，需要考虑替换字符时破坏 `ABC` 给 $j$ 带来的 $-1$ 的贡献。但我们不知道这个 `ABC` 在 $i - 1$ 是否被破坏，所以需要记录末尾不为 `XXA`，`XAB` 的情况。我们还会发现 `ABC` 的情况不能直接放在 `XXX` 里，他有可能次数不够优，但他多保证了一个 `ABC` 不被破坏，所以也要记。

分类讨论维护转移即可。

# Code

讲的比较简略请看代码，分类讨论比较屎，有问题请私，这个做法本身就是最劣解。

```cpp
#include<bits/stdc++.h>

using namespace std;
using ll = long long;

const int N = 3e5 + 5, K = 15, INF = 1e9;

int T, n, k;
int f[N][K][10];
string s;

void Solve() {
	cin >> s >> k; 
	n = s.size();
	s = '#' + s;
	for (int i = 0; i <= n; i++) {
		for (int j = 0 ; j <= k + 2; j++) {
			f[i][j][0] = f[i][j][1] = f[i][j][2] = f[i][j][3] = f[i][j][4] = f[i][j][5] = INF;
		}
	}
	f[0][1][0] = f[0][1][3] = f[0][1][4] = 0; 
	for (int i = 1; i <= n; i++) {
		for (int j = 0; j <= k + 1; j++) {
			char c = s[i];
			if (i <= n - 2 && s.substr(i, 3) == "ABC") {
				f[i][j][0] = f[i - 1][j][0];
				f[i][j][1] = f[i - 1][j][0];
				f[i][j][2] = f[i - 1][j + 1][1] + 1;
				f[i][j][3] = f[i - 1][j + 1][0] + 1;
				f[i][j][4] = f[i - 1][j][0];
				f[i][j][5] = f[i - 1][j][2] + 1;
			} else if (i >= 2 && i <= n - 1 && s.substr(i - 1, 3) == "ABC") {
				f[i][j][0] = f[i - 1][j][0];
				f[i][j][1] = min(f[i - 1][j][3] + 1, f[i - 1][j + 1][1] + 1);
				f[i][j][2] = f[i - 1][j][1];
				f[i][j][3] = f[i - 1][j][0];
				f[i][j][4] = min(f[i - 1][j][3], f[i - 1][j + 1][1] + 1);
				f[i][j][5] = f[i - 1][j - 1][2] + 1;
			} else if (i >= 3 && s.substr(i - 2, 3) == "ABC") {
				f[i][j][0] = f[i - 1][j][0];
				f[i][j][1] = min(f[i - 1][j + 1][2] + 1, f[i - 1][j][4] + 1);
				f[i][j][2] = f[i - 1][j][1] + 1;
				f[i][j][3] = f[i - 1][j][0];
				f[i][j][4] = f[i - 1][j][0];
				f[i][j][5] = f[i - 1][j][2]; 
			} else {
				f[i][j][0] = f[i - 1][j][0];
				if (c == 'A') f[i][j][1] = f[i - 1][j][0];
				else f[i][j][1] = f[i - 1][j][0] + 1;
				if (c == 'B') f[i][j][2] = f[i - 1][j][1];
				else f[i][j][2] = f[i - 1][j][1] + 1;
				if (j && c == 'C') f[i][j][5] = f[i - 1][j - 1][2];
				else if(j) f[i][j][5] = f[i - 1][j - 1][2] + 1;
				if (c != 'A') f[i][j][3] = f[i - 1][j][0];
				else f[i][j][3] = f[i - 1][j][0] + 1;
				if (c != 'B') f[i][j][4] = f[i - 1][j][0];
				else f[i][j][4] = min(f[i - 1][j][0] + 1, f[i - 1][j][3]);
			}
			f[i][j][0] = min({f[i][j][0], f[i][j][1], f[i][j][2], f[i][j][3], f[i][j][4], f[i][j][5]});
			f[i][j][3] = min({f[i][j][3], f[i][j][2], f[i][j][5]});
			f[i][j][4] = min({f[i][j][4], f[i][j][1], f[i][j][5]});
		}
	} 
	cout << (f[n][k + 1][0] >= INF ? -1 : f[n][k + 1][0]) << '\n';
	return ;
}

int main() {
	for (cin >> T; T--; Solve()) ;
	return 0;
}
```

# Gain

- 锻炼分讨，调试，手模能力
- 多观察猜想性质

---

### 题解 9：题解：AT_abc462_f [ABC462F] More ABC

- 作者：litangzheng（UID 1412732）
- 发布时间：2026-07-09 20:59
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/all1zgbz

### 前言：  

没想到还有题解写。  

### 思路：  

特判 `-1` 的情况很简单，只需比较原有的 `ABC` 和增加的 `ABC` 的总字符数与 $n$ 即可。  

发现多个 `ABC` 间不会相互包含，于是我们可以定义一个 DP 状态 $dp_{i,j,0/1/2}$，代表目前已经增加了 $j$ 个 `ABC`，正在考虑第 $i$ 个字符是否替换为 `A` 或 `B` 或 `C` 时所需的最小代价。初始 $dp_{1,0,0}=1$，其余皆为极大值，答案就为 $dp_{n+1,k,0}$ 和  $dp_{n+1,k,1}$ 和  $dp_{n+1,k,2}$ 中的最小值。  

一般情况下的转移很好写，只需判断当前字符是否为 `A` 或 `B` 或 `C` 即可。唯一需要注意的是原字符串中的 `ABC` 出现的时候，为了使 `ABC` 的数量不变，直接分类讨论，更改 `ABC` 中的字符，让 $dp_{i,j,0/1/2}$ 转移到 $dp_{i+1,j,0}$ 或 $dp_{i+2,j,0}$ 或 $dp_{i+3,j,0}$。具体过程可见代码。  

于是这道题没了，下面是代码。  

### 代码：  
```cpp
#include<bits/stdc++.h>
using namespace std;
const int INF=1e8;
int T,n,k,cnt,dp[300005][15][3];
string s;
bool vis[300005];
int main(){
	ios::sync_with_stdio(0);cin.tie(0);cout.tie(0);
	cin>>T;while(T--){
		cin>>s>>k;n=s.length();s=' '+s;
		cnt=0;for(int i=1;i<=n;i++) vis[i]=0;
		for(int i=1;i<=(n+3);i++) for(int j=0;j<=(k+1);j++) dp[i][j][0]=dp[i][j][1]=dp[i][j][2]=INF;
		dp[1][0][0]=0;
        //数组清零与 DP 初始化
		for(int i=1;i<=(n-2);i++){
			if(s[i]=='A'&&s[i+1]=='B'&&s[i+2]=='C'){
				cnt++;vis[i]=1;
			}
		}//统计原有的 ABC 个数与所处位置
		if((cnt+k)*3>n){cout<<-1<<"\n";continue;}//特判
		for(int i=1;i<=n;i++){
			for(int j=0;j<=k;j++){
				if(vis[i]){
					int mi=min({dp[i][j][0],dp[i][j][1],dp[i][j][2]});
					dp[i+3][j][0]=min(dp[i+3][j][0],mi);//直接跳过这个 ABC
					dp[i+2][j][0]=min(dp[i+2][j][0],dp[i][j][1]+2);//把 AB 改为 BC，与前面的 A 组成一个 ABC
					dp[i+1][j][0]=min(dp[i+1][j][0],dp[i][j][2]+1);//把 A 改为 C，与前面的 AB 组成一个 ABC
				}//对原有的 ABC 的转移
				else{
					int mi=min({dp[i][j][0],dp[i][j][1],dp[i][j][2]});
					dp[i+1][j][0]=min(dp[i+1][j][0],mi);//不修改这个字符
					if(s[i]=='A') dp[i+1][j][1]=min(dp[i+1][j][1],dp[i][j][0]);
					else dp[i+1][j][1]=min(dp[i+1][j][1],dp[i][j][0]+1);//分类讨论此字符改为 A 时的情况
					if(s[i]=='B') dp[i+1][j][2]=min(dp[i+1][j][2],dp[i][j][1]);
					else dp[i+1][j][2]=min(dp[i+1][j][2],dp[i][j][1]+1);//分类讨论改为 B 时的情况
					if(s[i]=='C') dp[i+1][j+1][0]=min(dp[i+1][j+1][0],dp[i][j][2]);
					else dp[i+1][j+1][0]=min(dp[i+1][j+1][0],dp[i][j][2]+1);//分类讨论改为 C 时的情况
				}//对一般情况的转移
			}
		}
		cout<<min({dp[n+1][k][0],dp[n+1][k][1],dp[n+1][k][2]})<<"\n";//输出答案
		
	}
}
//完结撒花！！！
```

---

### 题解 10：题解：AT_abc462_f [ABC462F] More ABC

- 作者：sonny2011（UID 1438493）
- 发布时间：2026-06-21 20:29
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/uxy6ohnj

### Solution
考虑 dp。  
设 $dp_{i,j}$ 是前 $i$ 个字符增加 $j$ 个的最小代价。考虑转移。  
要么不动，那么从 $dp_{i - 1 , \cdots}$ 转移来，要么考虑造一个，从 $dp_{i - 3 , \cdots + 1}$ 转移来。  
那为什么用省略号代替呢，其实在新加的过程中可能会出现新的本来就有的，于是要考虑去加加减减，具体细节看代码。  
时间复杂度 $O(nk)$。
### AC Code
```cpp
#include<bits/stdc++.h>
using namespace std;
#define ll long long
#define ull unsigned long long
#define lll __int128
#define ld long double
#define pb push_back
#define mk make_pair
#define ppcnt __builtin_popcount
#define sort stable_sort
string s;
int n,k;
int dp[300010][15];
int a[300010],b[300010],c[300010];
void solve()
{
    cin>>s>>k;
    n=s.size();
    s=" "+s;
    for(int i=0;i<=n+1;++i)for(int j=1;j<=k+1;++j)dp[i][j]=0x3f3f3f3f;
    for(int i=1;i<=n;++i)a[i]=b[i]=c[i]=0;
    for(int i=3;i<=n;++i)
    {
        if(s[i-2]!='A')b[i]++;
        if(s[i-1]!='B')b[i]++;
        if(s[i]!='C')b[i]++;
        c[i]=(b[i]==0);
        a[i]+=c[i];
        a[i+1]+=c[i];
        a[i+2]+=c[i];
    }
    for(int i=1;i<=n;++i)
    {
        for(int j=1;j<=k;++j)
        {
            if(j+c[i]<=k)dp[i][j]=min(dp[i][j],dp[i-1][j+c[i]]);//不操作
            if(i>=3)dp[i][j]=min(dp[i][j],dp[i-3][j-1+a[i]]+b[i]);//操作
        }
    }
    cout<<(dp[n][k]>=0x3f3f3f3f?-1:dp[n][k])<<"\n";
}
int main()
{
    std::ios::sync_with_stdio(false);cin.tie(0);cout.tie(0);
    int T;
    cin>>T;
    while(T--)solve();
    return 0;
}
```

---

### 题解 11：ABC462F 多维DP+分类讨论

- 作者：cspjtos（UID 1772394）
- 发布时间：2026-06-18 22:20
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/s7gqdhmv

::::info[传送门]
以前都是概括大意的，后来发现题目本身就挺简洁的……所以放个传送门吧：
[洛谷](https://www.luogu.com.cn/problem/AT_abc462_f)，
[Atcoder](https://atcoder.jp/contests/abc462/tasks/abc462_f)。
::::
::::info[分析]
看到数据范围，考虑使用 DP。

首先要定义状态：$dp_{i,j}$ 是只看到第 $i$ 个为止，在原有 `ABC` 个数基础上增加 $j$ 个，最少需要的次数。

然后做个辅助数组，$dfr_i$ 表示在原字符串中，$i$，$i-1$，$i-2$ 三个位置中，有几个和以 $i$ 的 `ABC` 不符。

为啥这么定义状态？

$k$ 范围很小，且可以证明，当 $j<0$ 或者 $j>k$ 的讨论是没有意义的。
- 若 $j<0$，为啥要比原来少呢？（详解见下）
- 若 $j>k$，为啥要比需要的还多呢？完全可以在前面步骤完成。

:::info[为啥不需要讨论 $j<0$]
我们完全可以在另外一种顺序中达到相同的结果：先在前面先构造出一个新的 `ABC`，然后后面再消除其他，所以不需要讨论 $j<0$。
:::
因为 `ABC` 三个字符没有重复，所以一个字符要么属于 `ABC` 中一个，不然就是“群众”。考虑在遍历 `ABC` 最后一个字符（也就是 `C`）时修改，是唯一可以顾全大局的做法。

时间复杂度 $O(nk)$，对于数据，完全可以。

所以开始 DP，分类讨论：
:::info[使当前遍历点 $i$ 是一个 `ABC` 的最后一个字符]{open}
首先统计会不会消除前面以$i$，$i-1$，$i-2$ 三个位置结尾的 `ABC` 序列。如果会，$f=1$，否则，$f=0$（**注意，自己如果本来就是，也算被破坏，要重建**）。

- 如果这个点已经是原来的字符串某个 `ABC` 结尾，那么，就完全没有必要修改。因为 `ABC` 长度为 $3$，并且会比前面只看到 $i-3$ 时多一个 `ABC`。把 $dp_{i-3,j-1+f}$ 拿来用就行了。
- 如果这个点不是原来的字符串某个 `ABC` 结尾，那么，就要把不跟 `ABC` 对应的字符改掉。以此类推，也把 $dp_{i-3,j-1+f}$ 结果再加上不对应的字符数就行了。

发现两个可以合并。
:::
:::info[使当前遍历点 $i$ **不一定**（而不是一定不是）是一个 `ABC` 的最后一个字符]{open}
- 如果这个点已经是原来的字符串某个 `ABC` 结尾，那么，前面已经讨论过改成的，这次不需要讨论了。
- 如果这个点不是原来的字符串某个 `ABC` 结尾，那么，也不需要管。把 $dp_{i-1,j}$ 结果拿来用就行了。
:::

::::
::::success[AC Code]

```cpp
#include<iostream>
#include<cstring>
#define LL long long
#define F(i,k,n) for(int i=k;i<=n;++i)
#define RF(i,k,n) for(int i=k;i>=n;--i)
using namespace std;
int dp[300005][15];
int dfr[300005];
signed main(){
	ios::sync_with_stdio(0),cin.tie(0),cout.tie(0);
	int _;
	cin>>_;
	while(_--){
		string s;
		cin>>s;
		int k;
		cin>>k;
		int n=s.size();
		s=' '+s;
		dfr[1]=dfr[2]=3;
		F(i,3,n){
			dfr[i]=((s[i-2]!='A')+(s[i-1]!='B')+(s[i]!='C'));
		}
		F(i,0,n){
			dp[i][0]=0;
			F(j,1,k){
				dp[i][j]=1e9;
			}
		}
		F(i,1,n){
			F(j,0,k){
				if(i>=3){
					//make it is
					int f=dfr[i-1]==0||dfr[i-2]==0||dfr[i]==0;
					if(j-1>=0)
						dp[i][j]=min(dp[i][j],dp[i-3][j-1+f]+dfr[i]);
					//make it isn't
					if(dfr[i]!=0){
						if(j-1>=0)
							dp[i][j]=min(dp[i][j],dp[i-1][j]);
					}
				}
			}
		}
		if(dp[n][k]==1e9){
			cout<<-1<<'\n';
		}else{
			cout<<dp[n][k]<<'\n';
		}
		F(i,1,n){
			memset(dp[i],0,sizeof(dp[i]));
		}
	}
	return 0;
}


```
[评测记录](https://atcoder.jp/contests/abc462/submissions/76778478)。
::::

---

### 题解 12：题解：AT_abc462_f [ABC462F] More ABC

- 作者：jhgfds_（UID 1024004）
- 发布时间：2026-06-18 14:55
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/0bj9yj69

想起了之前做到的一个题：[CF2125F Timofey and Docker](https://www.luogu.com.cn/problem/CF2125F)。和这个题看着没什么区别，于是我被迫学习 wqs 二分。

先求原串 `ABC` 的个数 $x$，则要选择恰 $x+k$ 个位置 $p_1,p_2,\cdots,p_{x+k}$，满足 $p_i-p_{i-1}\ge3(i=1,2,\cdots x+k)$，这里 $p_0=0$。记 $w_i=[s_{i-2}\ne\texttt{A}]+[s_{i-1}\ne\texttt{B}]+[s_{i}\ne\texttt{C}]$，则要最小化 $\sum\limits_{i=1}^{x+k}w_{p_i}$。

可以想到 $O(n^2)$ 做法：$f_{i,j}$ 表示前 $i$ 个字符中选了 $j$ 个位置的最小代价，不难看出 $f_{i,j}=\min(f_{i-1,j},f_{i-3,j-1}+w_i)$。

wqs二分优化即可。

code:

```cpp
#include<bits/stdc++.h>
#define low(x) ((x)&(-x))
#define int long long
#define db long double
#define y0 jp8akioi
#define y1 jbhakioi
#define yn baka24akioi
#define fls fflush(stdout)
using namespace std;
inline void read(int &x){
    x=0;char c=getchar();bool neg=0;
    for(;!isdigit(c);c=getchar())neg=(c=='-');
    for(;isdigit(c);c=getchar())x=(x<<1)+(x<<3)+(c^48);
    if(neg)x=-x;
}
inline void read(string &x){
    x="";char c=getchar();
    for(;isspace(c);c=getchar());
    for(;!isspace(c)&&c!=EOF;c=getchar())x+=c;
}
inline void read(char &x){
    x=getchar();
    while(isspace(x))x=getchar();
}
template<typename... T>
inline void read(T&... x){
    (read(x),...);
}
template<typename T>
inline void chmx(T &x,T const &y){
    (x<y)?x=y:0ll;
}
template<typename T>
inline void chmn(T &x,T const &y){
    (x>y)?x=y:0ll;
}
string s;
int n,k,c[300005];
db dp[300005];
int pre[300005];
int get(int x){
    if(x<3)return 0;
    if(pre[x]==x-3)return get(x-3)+1;
    return get(x-1);
}
pair<db,int> calc(db x){
    for(int i=3;i<=n;i++){
        if(dp[i-1]<dp[i-3]+c[i]-x){
            dp[i]=dp[i-1],pre[i]=i-1;
        }
        else {
            dp[i]=dp[i-3]+c[i]-x,pre[i]=i-3;
        }
    }
    return {dp[n]+k*x,get(n)};
}
void slv(){
    read(s,k);
    n=s.size();
    s=' '+s;
    for(int i=3;i<=n;i++)if(s[i-2]=='A'&&s[i-1]=='B'&&s[i]=='C')k++;
    if(k*3>n){
        cout<<-1<<endl;
        return;
    }
    for(int i=3;i<=n;i++)c[i]=(s[i-2]!='A')+(s[i-1]!='B')+(s[i]!='C');
    db l=0,r=n,mid;
    while(l+1e-9<r){
        mid=(l+r)/2;
        int res=calc(mid).second;
        if(res<k)l=mid;
        else r=mid;
    }
    int ans=calc(mid).first+0.1;
    cout<<ans<<endl;
};
signed main(){
    int t;read(t);while(t--) 
    slv();
    return 0;
}
```

---

### 题解 13：题解：AT_abc462_f [ABC462F] More ABC

- 作者：hwq202314（UID 1187280）
- 发布时间：2026-06-17 15:51
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/g1l7ec0n

### 题目大意

给定一个仅包含大写英文字母的字符串 $S$ 和一个整数 $K$。你可以通过将 $S$ 中的某些字符替换为其他大写英文字母，来改变 $S$ 中子串 `ABC` 的出现次数。

问：若要使整个字符串中 `ABC` 的出现次数恰好比原串增加 $K$ 次，最少需要修改多少个字符？如果无法做到，输出 `-1`。

每个输入包含 $T$ 组测试数据。

- $1 \le T \le 10^5$
- $3 \le |S| \le 3 \times 10^5$
- $\sum |S| \le 3 \times 10^5$
- $1 \le K \le 10$

### 解题思路

由于 $\sum |S|$ 的范围较大，而 $K$ 的范围极小（$1 \le K \le 10$），考虑使用动态规划（DP）。

在从左到右扫描字符串 $S$ 的过程中，由于目标子串 `ABC` 的长度仅为 $3$，我们只需维护新串末尾匹配 `ABC` 的状态进度，以及当前新串与原串的 `ABC` 数量净差值。

#### 1. 状态定义
设 `dp[d][j]` 表示：
- $d$：当前新串中 `ABC` 的总数量与原串前缀中 `ABC` 的总数量的**差值（$\Delta$）**。
- $j$：当前新串末尾匹配 `ABC` 的进度状态。
  - $j = 0$：末尾不是 `A` 且不是 `AB`。
  - $j = 1$：末尾匹配到了 `A`。
  - $j = 2$：末尾匹配到了 `AB`。

由于每次修改可能会破坏原串已有的 `ABC`（导致差值变负），但由于最终要使增量达到 $K$，局部负向波动的范围非常有限。我们可以设置一个偏移量，方便起见我偏移量设为 $40$，将 $d$ 映射到 $[0, 80)$ 的安全数组索引内。

#### 2. 状态转移
设当前处理到原串的第 $i$ 个字符 $S[i-1]$。
- 首先预处理出原串以 $i$ 结尾是否自然结出了 `ABC`，记为 $ok[i]$。若 $ok[i] = 1$，则意味着在此处原串的 `ABC` 计数会自增，新串与原串的差值 $d$ 会相应 $-1$。
- 随后，我们枚举新串在第 $i$ 位要填入的字符 $c$。为了使方案最优化，候选字符集只需包含 `{'A', 'B', 'C', S[i-1]}`：
  - 若 $c = S[i-1]$，则修改代价 $x = 0$；否则 $x = 1$。
  - 根据字符 $c$ 和当前状态 $j$，转移到下一个状态 $nj$：
    - 若 $c =$ `A`，则 $nj = 1$。
    - 若 $c =$ `B` 且 $j = 1$，则 $nj = 2$。
    - 若 $c =$ `C` 且 $j = 2$，则新串成功结出一个 `ABC`，新串计数 $+1$（即 $nc = 1$），同时 $nj = 0$。
    - 其余情况 $nj = 0$。
- 新的差值 $nd = d + nc - ok[i]$。若 $nd$ 在合法范围内，则有状态转移方程：
  $$t[nd][nj] = \min(t[nd][nj], dp[d][j] + x)$$

通过滚动数组优化空间，即可在 $O(|S|)$ 的时间内高效完成转移。

### C++ 代码

::::info[abc462_f.cpp]

```cpp
#include <bits/stdc++.h>
#define Multiple
#define i32 int
#define u32 unsigned i32
#define c32 const i32
#define i64 long long
#define u64 unsigned i64
#define c64 const i64
#define dou double
#define vec vector
#define str string
#define pii pair< i32, i32 >
#define pdd pair< dou, dou >
#define fir first
#define sec second
#define il inline
#define pb push_back
#define SZ(s) ((int)s.size())
#define ALL(a) a.begin(), a.end()
#define MST(a, s) memset(a, s, sizeof(a))
#define U(i, a, b) for (i32 i = (a), i##E = (b); i <= i##E; ++i)
#define D(i, a, b) for (i32 i = (a), i##E = (b); i >= i##E; --i)
#define DEBUG(x) cerr << "[Debug] " << #x << " = " << (x) << '\n'
#define FRE(fn) freopen(fn ".in", "r", stdin), freopen(fn ".out", "w", stdout)
using namespace std;
il void IOS(c32 _) { ios::sync_with_stdio(0), cin.tie(0), cout << fixed << setprecision(_); }
bool MEM_ST;
namespace stO_HWQ_Orz {
c32 N = 80, S = 3e5 + 5, inf = 1e9;
i32 dp[N][3], t[N][3], ok[S];
il void Main() {
  str s; i32 k; cin >> s >> k;
  c32 n = SZ(s);
  ok[1] = ok[2] = 0;
  U(i, 3, n) ok[i] = (s[i - 3] == 'A' && s[i - 2] == 'B' && s[i - 1] == 'C') ? 1 : 0;
  U(d, 0, N - 1) U(j, 0, 2) dp[d][j] = inf;
  dp[N / 2][0] = 0; // N / 2 即为我设定的偏移量
  U(i, 1, n) {
    U(d, 0, N - 1) U(j, 0, 2) t[d][j] = inf;
    vec< char > C = { 'A', 'B', 'C', s[i - 1] };
    U(d, 0, N - 1) {
      U(j, 0, 2) {
        if (dp[d][j] == inf) continue;
        for (char c : C) {
          i32 x = (c == s[i - 1]) ? 0 : 1;
          i32 nj = 0, nc = 0;
          if (c == 'A') {
            nj = 1;
          } else if (c == 'B') {
            if (j == 1) nj = 2;
            else nj = 0;
          } else if (c == 'C') {
            if (j == 2) {
              nj = 0, nc = 1;
            } else {
              nj = 0;
            }
          } else {
            nj = 0;
          }
          i32 nd = d + nc - ok[i];
          if (nd >= 0 && nd < N) t[nd][nj] = min(t[nd][nj], dp[d][j] + x);
        }
      }
    }
    memcpy(dp, t, sizeof(dp));
  }
  i32 ans = inf, td = N / 2 + k;
  if (td >= 0 && td < N) U(j, 0, 2) ans = min(ans, dp[td][j]);
  if (ans >= inf) cout << -1 << '\n';
  else cout << ans << '\n';
}
il void Init() {}
}  // namespace stO_HWQ_Orz
bool MEM_ED;
int main() {
  IOS(6);
  clock_t START = clock();
#ifdef Multiple
  stO_HWQ_Orz::Init();
  int Case_T;
  cin >> Case_T;
  while (Case_T--) stO_HWQ_Orz::Main();
#else
  stO_HWQ_Orz::Main();
#endif
  return 0;
}
```
::::

### 后记
这题我因为数组开小了错了很多遍，加上打字慢没有在赛时通过。呜呜呜……

---

### 题解 14：题解：AT_abc462_f [ABC462F] More ABC

- 作者：lizexuanaibiancheng（UID 1061947）
- 发布时间：2026-06-16 22:58
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/car9rrpa

### 0x01. 字符编码

为了方便 DP，将字母编码为数字：
- `A` → 0
- `B` → 1
- `C` → 2
- 其他字母 → 3

### 0x02. DP 状态设计

我们只关心新产生了多少个 `ABC`，而不需要知道原串中 `ABC` 的具体位置。  
设处理完前 $i$ 个字符后，设 $f_{j,\,p_1,\,p_2}$ 表示：

- 比原串多出的 `ABC` 数量恰好为 $j$（$0\le j\le K$）；
- 当前最后一个字符（即第 $i$ 个字符）编码为 $p_1$；
- 倒数第二个字符编码为 $p_2$。

满足上述条件的最小修改次数。  
初始时未处理任何字符，虚拟两个字符为“其他”（编码 3），即 $p_1=3,\ p_2=3$，多出数量 $j=0$，故 $f_{0,\,3,\,3}=0$，其余状态为无穷大。

### 0x03. 转移

顺序扫描到原串第 $i$ 个字符，设其原编码为 $c_0$。同时预处理原串中每个位置是否为某个 `ABC` 的结尾，记为 $end_i$（$0$ 或 $1$）。

枚举上一个状态 $f_{j,\,p_1,\,p_2}$（已处理完前 $i-1$ 个字符），考虑将当前字符**修改为**编码 $c$（$c\in\{0,1,2,3\}$），则：

- 新的倒数第二个字符变为原来的 $p_1$，新的最后一个字符变为 $c$，即新状态为 $(c,\ p_1)$。
- 这一步是否新产生一个 `ABC`：只有当 $p_2=0$（A）、$p_1=1$（B）、$c=2$（C）时，新产生 $1$ 个，记 $add = 1$，否则 $add = 0$。
- 比原串多出的数量变化：$\Delta = add - end_i$。
- 新的多出总数 $j' = j + \Delta$（需在 $[0,K]$ 内）。
- 修改代价：若 $c = c_0$ 则代价为 $0$，否则为 $1$。

转移方程：
$$ f_{i,\ j',\ c,\ p_1} = \min\big( f_{i,\ j',\ c,\ p_1},\ \; f_{i-1,\ j,\ p_1,\ p_2} + [c\neq c_0] \big) $$

### 0x04. 答案

处理完整个字符串后，最终答案为：
$$ \min_{p_1=0}^{3} \min_{p_2=0}^{3} f_{N,\ K,\ p_1,\ p_2} $$
若答案为无穷大，输出 $-1$。

### 0x05. 实现细节

由于 $i$ 只依赖 $i-1$，可以用滚动数组，只需保留两层。状态总数 $(K+1)\times 4\times 4 \le 176$，每层枚举 $4$ 种新字符，总复杂度 $O(NK)$，非常宽松。

---

### 题解 15：题解：AT_abc462_f [ABC462F] More ABC

- 作者：lzm2025（UID 1819921）
- 发布时间：2026-06-16 18:54
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/85ojkrct

## 题意简述
给定一个字符串 $s$。问最少要修改 $s$ 的多少个字符才能使 $s$ 的 `ABC` 子串数量正好增加 $K$。

## 思路
不妨将 $s$ 中所有不是 `A`、`B`、`C` 之一的字符修改为 `D`。

考虑 DP。由于一个位置是否匹配只和上两位是否为 `AB` 有关。设 $dp_{i,j,k}$ 表示当前处理到第 $i$ 位，增加了 $j$ 个 `ABC` 子串。$k = 0,1,2$ 表示前面没有匹配 `A` 和 `AB`，已经匹配了 `A` 和已经匹配了 `AB`。

枚举第 $i$ 位变为 $ c$，$c$ 为 `A`、`B`、`C`、`D` 中的一种，则代价为 $[s_i \ne c]$。

对于一个状态 $dp_{i-1,j,k}$：

- 若 $c$ 为 `A`，则新的状态 $k' = 1$。
- 若 $c$ 为 `B`，则新的状态 $k' = 2$ 当且仅当已经匹配了 `A`，即 $k = 1$。
- 若 $c$ 为 `C`，则我们匹配了一个 `ABC`，新的子串数量 $j' = j + 1$。
- 否则，$j' = j$，$k' = 0$。

最后，如果 $s_{i-2}$、$s_{i-1}$、$s_i$ 为 `A`、`B`、`C`，则我们“破坏”了一个 `ABC`，$j' \gets j' - 1$。

转移方程为 $dp_{i,j',k'} \gets \min\{dp_{i,j',k'},dp_{i-1,j,k} + [s_i \ne c]\}$。由于 $k' < 0$ 时一定破坏了之前的 `ABC`，不如不进行操作；$k' > K$ 时可以停止操作。故仅需考虑 $k' \in [0,K]$ 的情况。

最终答案就是 $\min dp_{n,k,i}$。时间复杂度为 $O(nk)$，常数较大。

## 代码
我使用了滚动数组优化，但也不是必要。
```cpp
#include <bits/stdc++.h>
using namespace std;
int t, k;
string s;
int dp[2][11][4];
int ans;
signed main() {
  cin.tie(nullptr);
  cout.tie(nullptr);
  ios::sync_with_stdio(false);
  cin >> t;
  while (t--) {
    cin >> s >> k;
    memset(dp, 0x3f, sizeof(dp));
    dp[1][0][0] = 0;
    for (int i = 0; i < s.size(); i++) {
      memset(dp[i & 1], 0x3f, sizeof(dp[i & 1]));
      bool flag = i >= 2 && s[i - 2] == 'A' && s[i - 1] == 'B' && s[i] == 'C';
      for (int j = 0; j <= k; j++)
        for (int l = 0, c, n, ex; l < 3; l++)
          for (char m = 'A'; m <= 'D'; m++) { // 新的字符
            if (m == s[i] ||
                (m == 'D' && s[i] != 'A' && s[i] != 'B' && s[i] != 'C'))
              c = 0;
            else
              c = 1;
            ex = n = 0;
            if (m == 'A')
              n = 1; // 新的匹配状态
            if (l == 1 && m == 'B')
              n = 2;
            if (l == 2 && m == 'C') {
              n = 0;
              ex = 1;
            }
            ex = j - flag + ex; // 新的匹配数
            if (ex >= 0 && ex <= k)
              dp[i & 1][ex][n] = min(dp[i & 1][ex][n], dp[!(i & 1)][j][l] + c);
          }
    }
    ans = 0x3f3f3f3f; // 记得判无解
    for (int i = 0; i < 3; i++)
      ans = min(ans, dp[!(s.size() & 1)][k][i]);
    cout << (ans < 0x3f3f3f3f ? ans : -1) << '\n';
  }
}
```

---

### 题解 16：题解：AT_abc462_f [ABC462F] More ABC

- 作者：__Lavender__（UID 1208773）
- 发布时间：2026-06-16 17:36
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/yay2b4yy

本文约定字符串下标为 1-index。

考虑 dp。设 $f_{i,j}$ 为前 $i$ 个字符中增加 $j$ 个 $\text{ABC}$ 需要改的最小数量，$cnt_i$ 为前 $i$ 个字符中原来有多少个 $\text{ABC}$。对于每个字符 $i$，分类讨论以下两种情况：
- $s_{i-2}+s_{i-1}+s_i=\text{ABC}$

  此时更改当前字符 $\text{ABC}$ 的数量一定只减不增，改了不优，并要保证前边两个字符也不能改，故有 $f_{i,j}=f_{i-3,j}$。
- $s_{i-2}+s_{i-1}+s_i\ne\text{ABC}$
  - 不修改当前字符
    
    那增加的就只能由 $[1,i-1]$ 来贡献，有 $f_{i,j}=f_{i-1,j}$。
  - 修改当前字符

    若修改，一定将 $s_{i-2}+s_{i-1}+s_i$ 修改成 $\text{ABC}$，否则白白浪费一个次数，这样的话 $[i-2,i]$ 就确定了，只能从 $f_{i-3}$ 转移。当前要增加 $j$ 个，那一共有 $cnt_i+j$ 个 $\text{ABC}$，$i-3$ 位置就应该有 $cnt_i+j-1$ 个（后面还凑了一个），进而推出 $i-3$ 位置应该增加 $cnt_i+j-1-cnt_{i-3}$ 个。故有 $f_{i,j}=f_{i-3,cnt_i+j-1-cnt_{i-3}}+cost$，其中 $cost$ 为变成 $\text{ABC}$ 的代价。
  
  两种情况取 $\min$ 即可。
```cpp
#include<iostream>
#include<cstring>
using namespace std;
const int N=3e5+5,K=15,inf=0x3f3f3f3f;
int f[N][K],cnt[N];
int dis(string s,string t){
    int ret=0;
    for(int i=0;i<s.size();i++) ret+=(s[i]!=t[i]);
    return ret;
}
void solve(){
    string s;
    int k,n;
    cin>>s>>k;
    n=s.size();
    s=" "+s;
    cnt[0]=0;
    for(int i=0;i<=n;i++)   for(int j=0;j<=k;j++)   f[i][j]=inf;
    for(int i=3;i<=n;i++)   cnt[i]=cnt[i-1]+(s.substr(i-2,3)=="ABC");
    for(int i=0;i<=n;i++) f[i][0]=0;
    for(int i=3;i<=n;i++){
        for(int add=1;add<=k;add++){
            if(s.substr(i-2,3)=="ABC"){
                f[i][add]=f[i-3][add];
            }
            else{
                f[i][add]=min(f[i-1][add],f[i-3][add+cnt[i]-cnt[i-3]-1]+dis(s.substr(i-2,3),"ABC"));
            }
        }
    }
    if(f[n][k]!=inf)    cout<<f[n][k]<<"\n";
    else    cout<<"-1\n";
}
int main(){
    ios::sync_with_stdio(false);
    cin.tie(0);
    cout.tie(0);
    int t;
    cin>>t;
    while(t--)  solve();
    return 0;
}
```

---

