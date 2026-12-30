# AT_arc103_c [ARC103E] Tr/ee

- 难度：提高+/省选−（difficulty=5）
- 标签：构造
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc103_c

## 题目描述

[problemUrl]: https://atcoder.jp/contests/arc103/tasks/arc103_c

给定一个长度为 $n$ 的字符串 $s$。是否存在满足以下条件的 $n$ 个顶点的树？

- 每个顶点被编号为 $1,2,\ldots,n$；
- 每条边被编号为 $1,2,\ldots,n-1$，其中第 $i$ 条边连接顶点 $u_i$ 和 $v_i$；
- 当 $s$ 的第 $i$ 个字符为 `1` 时，存在一种移除某条边的方式，使得能生成一个大小为 $i$ 的连通块；
- 当 $s$ 的第 $i$ 个字符为 `0` 时，无论如何移除一条边，都无法生成大小为 $i$ 的连通块；

如果存在满足条件的树，请构造一个符合条件的树。

## 输入格式

输入通过标准输入给出，格式如下：

> $ s $

## 输出格式

如果不存在满足条件的 $n$ 个顶点的树，输出 `-1`。

如果存在满足条件的 $n$ 个顶点的树，输出 $n-1$ 行。第 $i$ 行输出以空格分隔的 $u_i$ 和 $v_i$。若有多个符合条件的树，输出任意一个均可。

## 样例

### 样例输入 #1

```text
1111
```

### 样例输出 #1

```text
-1
```

### 样例输入 #2

```text
1110
```

### 样例输出 #2

```text
1 2
2 3
3 4
```

### 样例输入 #3

```text
1010
```

### 样例输出 #3

```text
1 2
1 3
1 4
```

## 提示

### 约束条件

- $2 \leq n \leq 10^5$
- $s$ 是由 `0` 和 `1` 组成的长度为 $n$ 的字符串

### 样例解释 1

从 $n$ 顶点的树中移除一条边无法生成大小为 $n$ 的连通块。

### 样例解释 2

移除第 1 条或第 3 条边会生成一个大小为 1 的连通块和一个大小为 3 的连通块。移除第 2 条边会生成两个大小为 2 的连通块。

### 样例解释 3

无论移除哪条边，都会生成一个大小为 1 的连通块和一个大小为 3 的连通块。

翻译由 DeepSeek R1 完成

## 题解（共 11 篇，已抓取 11 篇）

### 题解 1：题解 AT4433 【[ARC103C] Tr/ee】

- 作者：皎月半洒花（UID 28313）
- 发布时间：2020-03-20 11:42
- 点赞：9
- 原文链接：https://www.luogu.com.cn/article/k6ks1aut

神仙构造orz。

其实本质上这种构造树形态的题目，只要熟悉不同形态的树的性质就不难做了吧？

首先显然的是 $s_n=0$，$s_1=1$ ，否则无解。并且这东西是有对称性的，割掉一个大小为 $k$ 的连通块一定也会割出一个大小为 $n-k$ 的连通块。所以可以如此判断是否存在解。

这种构造，如果强行定义的话，可能存在某种套路。思考这一种比较自然的构造方式：找到最大的连通块，让其成为 $1$ 的一棵子树，这样迭代做下去，最后再拿散点连上去，看上去有点合理，因为 $1$ 的连通块必然存在。但仔细思考就会发现这样做会使得很多不应该存在的大小的连通块出现。

但是至少发现，连散点是个比较好的方式，而上一个方法欠缺的就是难以准确构造连通块。这就可以把思路引到「菊花」上。发现对于一个 $k$ 阶菊花，只会产生大小为 $k-1$ 和 $1$ 的连通块。那么可以知道大概可以如此设计思路：枚举连通块大小 $p$ ，如果 $s_p=0$ ，那么就应该把 $p+2$ 号点也连在之前的某个菊花上 ，这样就不会出现 $size=p$ 的连通块；否则把 $p+2$ 连向单独拿出来作为一个新的新的菊花的重心连向 $p+1$ ，这样就会有 $size=p$ 的连通块了。

形式化地讲，考虑设 $1<q_1<q_2<\cdots <q_m<n$ 表示 $\{s_n\}$ 中那些值为 $1$ 的位置。那么构造出来的只需要是一个链套菊花，每个菊花大小是 $q_k-q_{k-1}$ 即可（差分）。

显然这种构造方式能凑出所有 $s_p=1$ 的 $p$ 来。接下来只需要考虑这样做为什么也可以保证 $s_p=0$ 的位置不构造出来。发现如果砍掉的边是菊花边而不是链边，那么只会有 $n-1$ 和 $1$ 这两种连通块；如果是链边，那么只会是某个 $q_k$ 和 $n-q_k$ ，由于之前已经判过了对称性，所以不难证明这样做是对的。

```cpp
#include <cstdio>
#include <cstring>
#include <iostream>

using namespace std ;

const int N = 200010 ;

int n ;
int m ;
int top ;
int cnt ;
char s[N] ;
int sz[N] ;
int stk[N] ;

int main(){
    cin >> (s + 1) ;
    n = strlen(s + 1) ;
    if (s[1] == '0') return puts("-1"), 0 ;
    if (s[n] == '1') return puts("-1"), 0 ;
    for (int i = 1 ; i < n ; ++ i)
        if (s[i] != s[n - i]) return puts("-1"), 0 ;
    /*
    for (int i = 1 ; i < n ; ++ i)
        if (s[i] == '1') stk[++ top] = i ;
    stk[++ top] = n ; int k ; cnt = 0 ;
    while (top) sz[++ cnt] = stk[top --] ;
    for (int i = 1 ; i < cnt ; ++ i)
        printf("%d %d\n", i, i + 1), sz[i] -= sz[i + 1] ;
    k = cnt ;
    for (int i = 1 ; i <= cnt ; ++ i)
        for (int j = 1 ; j <= sz[i] ; ++ j)
            printf("%d %d\n", i, ++ cnt) ;
    */
    m = 1 ;
    for (int i = 1 ; i < n ; ++ i){
        cout << i + 1 << " " << m << endl ;
        if (s[i] == '1') m = i + 1 ;
    }
    return 0 ;
}

```

#

---

### 题解 2：题解 AT4433 【[ARC103C] Tr/ee】

- 作者：StudyingFather（UID 22030）
- 发布时间：2020-05-02 19:23
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/1dw2cgm7

要想有解，易知需要满足下面三个条件：

1. $s_1=1$（树肯定是有叶子节点的）；
2. $s_n=0$（树切完一条边后肯定会分割成两个非空连通分量）；
3. $\forall i \in [1,n-1]$，都有 $s_i=s_{n-i}$（分出一个大小为 $i$ 的连通分量，意味着一定有一个大小 $n-i$ 的连通分量）。

这三个条件仅仅是必要条件吗？事实上是充要条件（满足这三个条件一定能构造出符合要求的树）。

下面给出一种构造方案：

我们设字符串中所有值为 $1$ 的位置下标共有 $k$ 个，分别是 $p_1,p_2,\ldots,p_k$。

我们先取一条长度 $k+1$ 的链作为主链，链上的点编号分别为 $1 \sim k+1$。

接下来，$\forall i \in [2,n]$，在主链上的第 $i$ 个点上挂 $p_i-p_{i-1}-1$ 个点即可。

易知这种方案一定能凑出 $s_p=1$ 的所有 $p$（得到 $p_i$ 只需要将 $i$ 号点和 $i+1$ 号点之间的边切掉就行），同时保证所有 $s_p=0$ 的 $p$ 切不出来。

```cpp
// Problem : E - Tr/ee
// Contest : AtCoder - AtCoder Regular Contest 103
// URL : https://atcoder.jp/contests/arc103/tasks/arc103_c
// Memory Limit : 1024 MB
// Time Limit : 2000 ms
// Powered by CP Editor (https://github.com/cpeditor/cpeditor)

#include <cstdio>
#include <cstring>
char s[100005];
int p[100005];
bool check()
{
 int n=strlen(s+1);
 for(int i=1;i<n;i++)
  if(s[i]!=s[n-i])return false;
 return true;
}
int main()
{
 scanf("%s",s+1);
 int n=strlen(s+1);
 if(s[1]!='1'||s[n]!='0'||!check())
 {
  puts("-1");
  return 0;
 }
 int tot=0;
 for(int i=1;i<=n;i++)
  if(s[i]=='1')p[++tot]=i;
 for(int i=1;i<=tot;i++)
  printf("%d %d\n",i,i+1);
 int cnt=tot+1;
 for(int i=1;i<=tot;i++)
 {
  int d=p[i]-p[i-1]-1;
  while(d--)
   printf("%d %d\n",i,++cnt);
 }
 return 0;
}
```

---

### 题解 3：题解：AT_arc103_c [ARC103E] Tr/ee

- 作者：ruik（UID 1241014）
- 发布时间：2025-01-07 20:49
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/qfhhsc3h

### 题意
给出一个的字符串 $s$，询问是否存在一棵节点数为 $i$ 的树，同时满足以下两个条件：

1. 对于所有的 $s_i=1$，一定存在一条边，使得删去这条边之后能得到一个大小为 $i$ 的连通块。

2. 对于所有的 $s_i=0$，一定不存在任何一条边，使得删去这条边之后能得到一个大小为 $i$ 的连通块。
### 判断是否存在
对于一个 $s$，共有三种情况可确立其不存在：

1. **若 $s_1=0$，则其不存在**。由于我们构造的是一棵树，所以其一定存在叶子结点，我们将叶子结点与其父亲相连的边切掉后单独的叶子结点便是一个大小为 $1$ 的连通块。

2. **若 $s_n=1$，则其不存在**。我们构造的树作为一个连通块其大小便为 $n$，在树当中选一边切断只能造出两个大小小于 $n$ 的连通块。

3. **若 $s_i \ne s_{n-i}$，则其不存在**。如果 $s_i$ 为 $1$，则代表一定存在一条边，使得删去这条边之后能得到一个大小为 $i$ 的连通块，此时另一个连通块的大小便为 $n-i$，反之亦然。
### 终于可以开始构造了
接着我们就可以开始构造树了，若所有的 $s_i$ 均为 $1$，那么我们可以构造一个链，在链上我们可以通过切割得到任何小于 $n$ 的连通块。如下图，图一为原树，图二至图四分别为 $i$ 由 $1$ 至 $n$ 的切法。
![](https://cdn.luogu.com.cn/upload/image_hosting/xjtic17d.png)
那若 $s_i=0$ 呢？我们只需要在这条链上的某些节点加边即可。比如对于 $s_i=0$，我们便需要将子树大小为 $i$ 的节点加儿子，使它子树的大小不再为 $i$。
### code

```
#include<bits/stdc++.h>

using namespace std;
int t,n;
char a[100200];
int main(){
	int wa=0,now=1,dian=1;
	scanf("%s",a+1);
	n=strlen(a+1);
	if(a[1]==48||a[n]==49){puts("-1");return 0;}
	for(int i=1;i<n-i;i++)
		if(a[i]!=a[n-i])wa=1;
	if(wa){puts("-1");return 0;}
	for(int i=1;i<=n-i;i++){
		if(a[i]==49){
			printf("%d %d\n",now,dian+1);
			now=dian=dian+1;
		}
		else {
			printf("%d %d\n",now,dian+1);
			dian++;
		}
	}
	while(dian<n){
		printf("%d %d\n",now,++dian);
	}
	return 0;
}
```

---

### 题解 4：题解 AT4433 【[ARC103C] Tr/ee】

- 作者：P31pr（UID 315191）
- 发布时间：2021-02-06 12:06
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/sowny6m9

做完这道题后感觉自己可能是灵感爆发，竟然只花了10min就AC了。看了看题解发现题解的做法挺难想也挺复杂的，这里介绍自己的比较简单的构造方法。

首先把要求的东西变成一个有根树，根是谁不重要，重要的是这能方便我们的思考。

转成有根树后，题目的要求就是，如果对一个 $i$ 有 $s_i=1$，那么就是要求存在大小为 $i$ 或 $n-i$ 的子树，否则就是不存在大小为 $i$ 或 $n-i$ 的子树。

这样看来，只要 $s_i=1$，那么必有 $s_{n-i}=1$。实际上 $s_i=s_{n-i}$ 就是有解的必要条件之一。

我们来看一看样例：$\mathtt{1111}$ 无解，为什么？观察发现是因为 $s_4=1$，而在删去一条边后是不可能有大小为 $n$ 的连通块的，那么 $s_n=0$ 也是有解的必要条件之一。

另外，由于一棵树必须有叶子，那么有解的另一个必要条件就是 $s_1=1$。

总结一下我们现在得到的性质，其实也就只是有解的必要条件：

- 对于任意的 $1 \le i \le n-1$，有$s_i=s_{n-i}$
- $s_1=1$
- $s_n=0$

接下来我们考虑给定的01串 $s$ 在满足了上述三个条件之后能否构造出符合条件的树，如果构造出来了，我们就顺便证明了上面三个条件是有解的充要条件。

由于树具有递归的性质，因此我们考虑一种类似归纳的构造方法，这样会比较自然。

首先，由于我们知道树一定有叶子，于是我们在草稿纸上画上一个神秘的圈圈：

![](https://cdn.luogu.com.cn/upload/image_hosting/g0203o1m.png)

接下来的事情就比较奇妙了，~~我也不知道自己是怎么想到的反正脑子里瞬间就冒出了这个想法~~对于一个之后的每一个 $s_i$，总是新建一个点，**如果 $s_i=1$ 就把它作为当前所有没有父亲的点的父亲，否则就让它孤零零地待着**（从左到右扫一遍给定的01串）。

上面那段话有点绕，我们根据样例 $\mathtt{1010}$ 模拟一下：

$s_1=1$：直接画个圈

$s_2=0$：再画个圈

![](https://cdn.luogu.com.cn/upload/image_hosting/6ccf544w.png)

$s_3=1$：再画个圈并且把它和之前的点连起来

![](https://cdn.luogu.com.cn/upload/image_hosting/pkq2f0vi.png)

对于最后一个点，我们发现它需要特殊处理，其实很简单，直接把它挂到前面一个点的上面就好了：

![](https://cdn.luogu.com.cn/upload/image_hosting/9nl1ky80.png)

直觉上来讲，这个构造方法是可行的（可以手造一些数据模拟一下），我们来稍微分析一下它的正确性。每当我们遇到一个 $s_i$，若 $s_i=1$ 则上述方法可以**保证存在一个大小为 $i$ 的子树**，否则不存在大小为 $i$ 的子树，又由于已经有 $s_i=s_{n-i}$，则对于任意的 $s_i=0$ 一定**既不存在大小为 $i$ 的子树又不存在大小为 $n-i$ 的子树**，因此该算法正确。另外由于 $s_{n-1}=s_1=1$，所以最后一定只剩一个没有父亲的节点，一定可以把第 $n$ 个节点只用一条边连上去。

如果没有看懂我的兜圈子描述可以结合代码理解：

```cpp
#include<cstdio>
#include<cstring>

const int N=1e5+5;
char s[N];
int n;
int tot,t[N];//t[]存储当前没有父亲的节点，tot存储当前没有父亲的节点个数
int u[N],v[N],e;

int main()
{
    scanf("%s",s+1);
    n=strlen(s+1);
    if(s[1]=='0'||s[n]=='1')//无解情况2,3
    {
        printf("-1\n");
        return 0;
    }
    for(int i=1;i<n;++i)//无解情况1
        if(s[i]!=s[n-i])
        {
            printf("-1\n");
            return 0;
        }
    for(int i=1;i<n;++i)
    {
        if(s[i]=='1')
        {
            for(int j=1;j<=tot;++j)//把没有父亲的节点全部连到当前节点上
            {
                ++e;
                u[e]=i;
                v[e]=t[j];
            }
            tot=1;
            t[1]=i;
        }
        else t[++tot]=i;//当前节点没有儿子
    }
    u[++e]=n;//连最后一个点
    v[e]=t[1];
    for(int i=1;i<=e;++i)
        printf("%d %d\n",u[i],v[i]);
    
    return 0;
}
```

---

### 题解 5：题解：AT_arc103_c [ARC103E] Tr/ee

- 作者：pyz51（UID 1188369）
- 发布时间：2026-09-21 15:07
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/p2942qo6

[AC 记录](https://atcoder.jp/contests/arc103/submissions/79413293)

首先判断什么时候输出 $-1$。一个节点一定能被切下来，所以 $s_1$ 一定是 $1$。删去一条边一定得不到 $n$ 个点，所以 $s_n$ 一定是 $0$。随后子树内和子树外一定可以同时取到，所以 $s_{n-i}$ 和 $s_i$ 一定相等。

我们从前往后考虑。对于一串连续的 $1$，其中每个都要能取到，最简单的满足条件的结构就是链，所以如果当前位是 $1$，就把前面已经处理好的接到这个点上。

接下来如果遇到 $0$ 就要想办法处理。首先要保证前面能取到，所以先把前面接过来；随后要保证当前不能取到，所以我们不断从后面选下一个点接过来作为当前点的子节点，直到当前被选过来的点是 $1$ 并被接上后停止。

可以发现这样处理可以同时保证在下一次被别的点接上之后为 $0$ 的时候不能取到，而最后一个为 $1$ 的位置恰好能取到，那么这个题就做完了。

# AC Code

```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=1e6+5;
const int M=2e5+5;
const int inf=2147483647;
const long long lof=9223372036854775807;
#define ll long long
#define bug cout<<"...here..."<<endl;
#define mem(a,b) memset(a,b,sizeof a)
#define CLOSE ios::sync_with_stdio(false);cin.tie(0);cout.tie(0);
#define F first
#define S second
#define lowbit(x) (x&-x)
inline ll read(){
    ll x=0,f=1;
    char ch=getchar();
    while(ch<'0'||ch>'9'){
        if(ch=='-') f=-1;
        ch=getchar();
    }
    while(ch>='0'&&ch<='9'){
        x=(x<<1)+(x<<3)+(ch^48);
        ch=getchar();
    }
    return x*f;
}
int Stack[105];
inline void print(ll x){
    int cnt=0;
    if(x<0) putchar('-'),x=-x;
    while(x){
        Stack[++cnt]=x%10;
        x/=10;
    }
    while(cnt--) putchar((char)Stack[cnt+1]+'0');
    return;
}
int n,fa[N];
string s;
int main(){
    CLOSE
    cin>>s;
    n=s.size();
    s=" "+s;
    if(s[1]=='0'||s[n]=='1'||s[n-1]=='0'){
        cout<<"-1";
        return 0;
    }
    for(int i=2;i<n;i++){
        if(s[i]!=s[n-i]){
            cout<<"-1";
            return 0;
        }
    }
    for(int i=1;i<=n;i++){
        fa[i]=i;
    }
    for(int i=1;i<=n;i++){
        if(s[i]=='1'){
            fa[fa[i-1]]=fa[i];//链起来
        }
        else{
            fa[fa[i-1]]=fa[i];//先链起来
            int j=i;
            while(j<n&&s[j]=='0') ++j;//往后选点
            for(int k=i+1;k<=j;k++){
                fa[k]=fa[i];//作为子节点
            }
            i=j;
        }
    }
    for(int i=1;i<=n;i++) if(fa[i]!=i) cout<<i<<' '<<fa[i]<<'\n';
    return 0;
}
```

---

### 题解 6：题解：AT_arc103_c [ARC103E] Tr/ee

- 作者：sonny2011（UID 1438493）
- 发布时间：2026-09-21 13:59
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/21xukljt

首先判无解，当 $s_1 = 0$ 或 $s_n = 1$ 时一定无解，然后因为当你割出一个大小为 $x$ 的联通块后，一定还会出现一个大小为 $n - x$ 的联通块，于是当出现 $s_i \neq s_{n - i}$ 时，无解。  
然后对于有解的情况，从小到大考虑，假设现在考虑到了第 $i$ 位且此时 $s_i = 1$，我们考虑从前一个是 $1$ 的地方转移过来，转移的过程中如果大小不对只需要在此时这个节点上挂大小为 $1$ 的子树即可。  
时间复杂度 $O(n)$。
## AC Code
```cpp
#include<bits/stdc++.h>
using namespace std;
#define ll long long
#define uni unsigned int
#define ull unsigned long long
#define lll __int128
#define ld long double
#define pb push_back
#define mk make_pair
#define ppcnt __builtin_popcount
ll read()
{
    ll k=0,f=1;char c=getchar();
    while(c<'0'||c>'9'){if(c=='-')f=-1;c=getchar();}
    while(c>='0'&&c<='9')k=k*10+c-'0',c=getchar();
    return k*f;
}
string reads()
{
    string s;char c=getchar();
    while(c!='0'&&c!='1')c=getchar();
    while(c=='0'||c=='1')s+=c,c=getchar();
    return s;
}
int main()
{
    std::ios::sync_with_stdio(false);cin.tie(0);cout.tie(0);
    string s=reads();
    int n=s.size();
    s="0"+s;
    if(s[n]=='1'||s[1]=='0')
    {
        cout<<-1;
        return 0;
    }
    for(int i=1;i<n;++i)
    {
        if(s[i]!=s[n-i])
        {
            cout<<-1;
            return 0;
        }
    }
    int num=1;
    for(int i=1,last=0;i<=n;++i)if(s[i]=='1')while(num<=i-1)cout<<(num++)<<" "<<i<<"\n";
    cout<<n<<" "<<num;
    return 0;
}
```

---

### 题解 7：题解：AT_arc103_c [ARC103E] Tr/ee

- 作者：tfj_typhoon（UID 1018047）
- 发布时间：2026-07-14 18:12
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/hq4mb8ge

### 约定

设 $fa_u$ 代表 $u$ 的父亲，$sz_u$ 代表子树 $u$ 的大小。$s$ 的下标从 $1$ 开始。

### 可行性判定

我们知道断开树上的一条边 $(fa_u,u)$ 他会分开成为两部分，大小分别为：$sz_u$，$n-sz_u$，所以 $s$ 中第 $i$ 个位置为 $1$ 就说明有一个 $sz=i$ 或 $sz=n-i$ 的子树，也就是说 $\forall i\in [1,n-1]$，必然有 $s_i=s_{n-i}$。读者可以手动模拟，不难发现这是一个回文串。同时一个树必然有叶子节点，而且大小为 $n$ 的树不可能拆出一个大小为 $n$ 的连通块，这说明这个串的形态为：

$$1\underbrace{\cdots \;\cdots}_{\text{一个回文串}}10$$

### 构造方法

在上一板块中我们知道了这棵树中需要哪些子树大小。

如果 $sz_u>sz_v$，那么 $u$ 一定是 $v$ 的祖宗，于是按照需要的 $sz$ 从大到小排序（下文中的 $sz$ 均指已排序好的 $sz$），然后依次连接相邻两个点，这样就能造出一条可以将题目中所需的 $1$ 全部满足的链。

此时我们发现一些子树的大小可能会比预期的小，考虑再往这个子树的根上挂一些节点：因为一棵树必然有**叶子节点**，所以对于子树的根节点 $u$，再给它挂上 $(sz_u-sz_{u+1}-1)$ 个叶子节点就行了，这样不会产生新的连通块大小，因为上一部分中我们已经证明了 $s_1=s_{n-1}=1$。

一个细节问题：对于我们刚才构造的那条链最底部的节点，它也需要再挂上 $(sz_u-1)$ 个节点。

### 总结

本题的关键可以概括成：运用某些具有特殊性（例如加上或者去了都不影响正确性）的东西修正答案，以让其符合题目要求。

### 代码

```cpp
#include <bits/stdc++.h>
using namespace std;
const int N = 1e5+10;
string s;
int n,tot,a[N];
bool cmp(int a,int b) { return a>b; }
struct edge { int u,v; } e[N];
signed main() {
    ios::sync_with_stdio(false);
    cin.tie(0); cout.tie(0);
    cin>>s;
    n=s.size();
    s=" "+s;
    if(s[n]=='1' || s[1]=='0') {
        cout<<-1;
        return 0;
    }
    for(int i=1;i<=n/2;i++)
        if(s[n-i]=='1' && s[i]=='1') {
            // 必须要有一个子树大小为i的或为n-i
            a[++tot]=i;
        }
        else if(s[n-i]=='1' || s[i]=='1') {
            cout<<-1;
            return 0;
        }
    sort(a+1,a+1+tot,cmp);
    int m=0,lst=tot+1;
    a[0]=n;
    for(int i=1;i<=tot;i++) {
        e[++m]={i,i+1};
        for(int j=1;j<=a[i-1]-a[i]-1;j++)
            e[++m]={i,++lst};
    }
    for(int j=1;j<=a[tot]-1;j++)
        e[++m]={tot+1,++lst};
    for(int i=1;i<=m;i++)
        cout<<e[i].u<<' '<<e[i].v<<'\n';
    return 0;
}
```

::::info[AI 使用说明]{open}
本文在写作后使用了 DeepSeek 纠错、提出建议。

在写作时使用了 DeepSeek 辅助生成 LaTeX 代码。
::::

---

### 题解 8：题解：AT_arc103_c [ARC103E] Tr/ee

- 作者：fragile_cym（UID 532458）
- 发布时间：2026-09-21 15:19
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/wh48dlgy

[AC 记录](https://atcoder.jp/contests/arc103/submissions/79416575)
# 题目大意
给你一个长度为 $n$，值为 $0$ 或 $1$ 的数组 $b$，请构造一棵树 $n$ 个点的树，使得去掉树中的一条边能得到大小为 $i$ 的连通块当且仅当 $b_i = 1$，若无解则输出 $-1$。

数据范围：$2 \le n \le 10^5$

# 分析
首先很显然一下情况是无解的：
- $b_n = 1$
- $b_1 = 0$
- $b_i \ne b_{n-i}$

然后我们将节点 $2$ 到 $n$ 依次加入树中。记录 $u$ 为当前树的根节点，一开始 $u = 1$，如果 $b_{i-1} = 1$，那么让 $u$ 成为 $i$ 的子节点，从而形成一个大小为 $i-1$ 的连通块。否则 $i$ 成为 $u$ 的儿子，由于 $b_1 = 1$，此情况必然合法。

# AC 代码
```cpp
#include<bits/stdc++.h>
using namespace std;
string s;
int n,vis[100010];
int main(){
	cin>>s;
	n = s.size();
	for(int i = 1;i <= n;i++) vis[i] = s[i-1]-'0';
	bool flag = vis[n]|(vis[1]==0);
	for(int i = 1;i < n;i++){
		if(vis[i]!=vis[n-i]) flag = 1;
	}
	if(flag) cout<<-1;
	else{
		int u = 1;
		for(int i = 1;i < n;i++){
			cout<<u<<' '<<i+1<<'\n';
			if(vis[i]==1){
				u = i+1;
			}
		}
	}
}
```

---

### 题解 9：题解：AT_arc103_c [ARC103E] Tr/ee

- 作者：xukehg（UID 773878）
- 发布时间：2025-01-15 20:09
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/hqupqzhf

考虑一个字串合法的充要条件（默认字符串下标从 $1$ 开始）：

- $s_1 = 1$，证明显然。
- $s_n = 0$，也是显然。
- $s_i = s_{n - i}$，也是显然。

我们不妨认为一棵子树是合法的，则这棵子树内在忽略其他的节点的情况下断掉任意一条边均合法的。我们注意到假设一棵树合法，它的子树也应该合法，于是我们有了子树合法的充要条件（记 $sub_u$ 为以 $u$ 为根节点的子树的点的集合）：

- 以 $u$ 为根节点的子树如果合法，当且仅当 $\forall v \subseteq sub_u$，以 $v$ 为根节点的子树均和法，且 $s_{|sub_u|} = 1$。

到这里就可以尝试构造了：我们维护一个指针从后往前扫，维护上一个被扫到的位置 $lst$，每遇到一个 $s_i = 1$ 就在上一个构建的节点下挂 $lst - i$ 个没有儿子的节点，这些点显然是合法的。我们再新建一个节点，将下次被挂结点的点修改为它。不断重复这个过程，最后构建的一个结点大小一定为 $1$，从下往上推可知构造显然合法。

[记录。](https://atcoder.jp/contests/arc103/submissions/61708687)

---

### 题解 10：题解：AT_arc103_c [ARC103E] Tr/ee

- 作者：1234567s（UID 549001）
- 发布时间：2024-12-24 22:59
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/31hwjmly

首先，我们可以考虑无解的情况，因为是删边，所以一定会构成两个对称的连通块，其次一定有 $1$，没有 $n$。  
接下来我们不妨考虑一个特殊情况：除 $n$ 以外全都为 $1$，此时有一个显然的方式就是构造一条链。  
从 $size$ 角度看，这种情况足够特殊，因为从底向上依次会提供 $1$ ~ $n$ 的所有情况,现在只需要考虑如何将  $0$ 抠出。  
我们从底向上依次考虑，若此时点 $i$ 的 $size$ 并不存在，我们唯一的办法就是从根依次取点挂在这个点上，从而使得向上链中严格大于 $size$，使其不可能存在。如果存在则正常向上走一步即可。  
证明正确性，由于如此构造树的 $size$ 是递增的，因为无论哪种情况都会使当前点 $i$ 子树大小增加 $1$，构造完后方向本质是原链上的部分点，依次实现一种合法大小。 

```cpp
#include<bits/stdc++.h>
using namespace std;
#define N 100005
namespace lzz
{
	int fa[N];
	int n,flg; char s[N];
	int main()
	{
		scanf("%s",s+1),n=strlen(s+1);
		if(s[1]!='1'||s[n-1]!='1'||s[n]=='1')flg=1;
		for(int i=1;i<=n/2;i++)
		{
			if(s[i]!=s[n-i])flg=1;
		}
		if(flg)
		{
			cout<<"-1\n";
			return 0;
		}
		int now=n-1;
		for(int i=2;i<=n;i++)fa[i]=i-1;
		int t=1;
		for(int i=2;i<=n-2;i++)
		{
			if(s[i]!='1')
			{
				fa[t+1]=0;
				fa[t]=now,t++;//挂过去 
			}else now--;//向上走,去他管控的大小 
		}for(int i=1;i<=n;i++)if(fa[i])cout<<fa[i]<<" "<<i<<'\n';
		return 0;
	}
}
int main()
{
	return lzz::main();	
} 
```

---

### 题解 11：题解 [ARC103E] Tr/ee

- 作者：critnos（UID 203623）
- 发布时间：2023-07-22 14:29
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/dj9xib17

非常小清新而简单的构造，这就是放在月赛 B 的优秀题目啊。

显然 $s_1=1,s_n=0$ 且 $\forall 1\le i<n$ 有 $s_i=s_{n-i}$。

那么对于 $i\le \dfrac n 2$ 进行构造之后把这个树和其他的 $n-\dfrac n 2-1$ 个点挂在一个根上即可。

那么很明显前面的构造也是同理的，每次 $s_i=1$ 就把上一个 $s_j=1$ 对应的树和其他 $i-j-1$ 个点挂在 $i$ 上即可。

---

