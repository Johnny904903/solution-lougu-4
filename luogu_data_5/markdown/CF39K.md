# CF39K Testing

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：64000 KB
- 题目链接：https://www.luogu.com.cn/problem/CF39K

## 题目描述

你参与了一种新武器的测试。测试需要一个 $n×m$ 的网格，每个小网格长宽为 $1×1$。网格中包含了 $k$ 个物品，每个物品都是矩形的，物品的四条边平行于网格的边缘。任意两个物品不会相互覆盖，也不会相互接触。

武器的工作原理是机密。你只知道新武器可以攻击任意一个在网格内且面积不为 $0$ 的矩形区域，目标区域的四条边平行于网格的四条边。该区域必须完全覆盖一些物品，而且其他物品不能和目标区域相交。

你应该攻击至少 $1$ 个，至多 $3$ 个物品。任意一个物品必须完全位于目标区域内（击中了），或者完全位于目标区域外（没击中）。

你需要输出攻击方法的总数。

## 输入格式

第一行三个整数 $n$,$m$,$k$ ($1<=n,m<=1000;1<=k<=90$)
，分别表示网格的宽和高，物品的个数。

接下来 $n$ 行，每行 $m$ 个字符，`*`表示这个位置被物品占用，`.`表示这个位置是空的。

## 输出格式

一行，一个正整数，表示攻击方法的总数。

## 样例

### 样例输入 #1

```text
3 3 3
*.*
...
*..
```

### 样例输出 #1

```text
21
```

### 样例输入 #2

```text
4 5 4
.*.**
...**
**...
...**
```

### 样例输出 #2

```text
38
```

### 样例输入 #3

```text
2 2 1
.*
..
```

### 样例输出 #3

```text
4
```

## 题解（共 1 篇，已抓取 1 篇）

### 题解 1：题解：CF39K Testing

- 作者：jch123（UID 709433）
- 发布时间：2026-05-16 09:26
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/4h25x99r

## 题意：
网格上一些矩形，问多少个矩阵恰好完全包含 $1$ 到 $3$ 个矩阵，且没有碰到别的矩阵。
## 思路：
先将矩阵的行离散化，枚举上下边界 $[u,d]$，然后通过双指针扫列，给完全在 $[u,d]$ 和不完全在 $[u,d]$ 的赋两种不一样的值就可以不碰到别的矩阵了，代码也是好写的。
## 代码：
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
typedef pair<int,int> PII;
const int N=2010,M=220;
char mp[N][N];
PII c[N];
struct node
{
    int ax,ay,bx,by;
}a[M];
int b[M];
signed main()
{
    ios::sync_with_stdio(0);
    cin.tie(0),cout.tie(0);
    int n,m,k,ln=0,ans=0;
    cin>>n>>m>>k;
    k=0;
    for(int i=1;i<=n;i++)
        for(int j=1;j<=m;j++)
            cin>>mp[i][j];
    for(int i=1;i<=n;i++)
    {
        for(int j=1;j<=m;j++)
        {
            if(mp[i][j]=='*')
            {
                int x=i,y=j;
                while(mp[x+1][j]=='*') x++;
                while(mp[i][y+1]=='*') y++;
                for(int h=i;h<=x;h++)
                    for(int c=j;c<=y;c++)
                        mp[h][c]='.';
                a[++k]={i,j,x,y},b[++ln]=i,b[++ln]=x;        
            }
        }
    }
    b[++ln]=0,b[++ln]=n+1,sort(b+1,b+1+ln);
    ln=unique(b+1,b+1+ln)-(b+1);
    for(int i=1;i<=k;i++) a[i].ax=lower_bound(b+1,b+1+ln,a[i].ax)-b,a[i].bx=lower_bound(b+1,b+1+ln,a[i].bx)-b;
    // for(int i=1;i<=k;i++) cout<<a[i].ax<<" "<<a[i].ay<<" "<<a[i].bx<<" "<<a[i].by<<endl;
    for(int u=2;u<ln;u++)
    {
        for(int d=u;d<ln;d++)
        {
            int lp=0,res=0;
            for(int i=1;i<=k;i++)
            {
                if(a[i].bx<u||a[i].ax>d) continue;
                if(a[i].ax>=u&&a[i].bx<=d) c[++lp]={a[i].ay,1},c[++lp]={a[i].by,-1};
                else c[++lp]={a[i].ay,114},c[++lp]={a[i].by,-114};
            }
            sort(c+1,c+1+lp);
            c[0]={0,0},c[++lp]={m+1,0};
            for(int i=1;i<=3;i++)
            {
                int sl=0,sr=0,ct=0;
                for(int l=1,r=1;r<lp;r++)
                {
                    sr+=c[r].second,ct+=max(0ll,c[r].second);
                    if(!sr)
                    {
                        while(sl||ct>i)
                            sl-=c[l].second,ct-=max(0ll,c[l].second),l++;
                        if(!sl&&i==ct) res+=(c[r+1].first-c[r].first)*(c[l].first-c[l-1].first);
                    }
                }
            }
            ans+=res*(b[u]-b[u-1])*(b[d+1]-b[d]);
        }
    }
    cout<<ans;
    return 0;
}
```

---

